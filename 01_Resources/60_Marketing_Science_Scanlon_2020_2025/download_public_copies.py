"""Retrieve public copies from recorded access locations; never bypass access controls."""
import concurrent.futures, hashlib, html, json, re, subprocess, threading, time, unicodedata
from pathlib import Path
from urllib.parse import urljoin, urlparse
BASE = Path(__file__).resolve().parent
LOCK = threading.Lock()
BLOCKED = {'pubsonline.informs.org'}

def fetch(url, dest):
    host = urlparse(url).hostname or ''
    with LOCK:
        if host in BLOCKED:
            return {'url':url,'status':'host_access_block_previously_observed'}
    r = subprocess.run(['curl','-sSL','--max-time','25','--max-filesize','35000000','-o',str(dest),'-w','%{http_code}\n%{url_effective}',url], capture_output=True, text=True)
    parts=r.stdout.splitlines(); code=parts[0]if parts else '000'; final=parts[1]if len(parts)>1 else url
    result={'url':url,'final_url':final,'http_status':code,'status':'received'if r.returncode==0 and code=='200'else 'unavailable'}
    if code in {'401','403','429'}:
        with LOCK: BLOCKED.add(urlparse(final).hostname or host)
    return result

def retrieve(row):
    if row.get('local_path') and (BASE/row['local_path']).exists(): return row
    if row['category']=='journal_notice':
        row['download_status']='notice_metadata_retained';return row
    attempts=[];seen=set();queue=list(row['candidate_urls'])
    if row.get('download_url') and row['download_url'] not in queue:
        queue.insert(0,row['download_url'])
    # Direct PDFs and repository downloads precede DOI landing pages.
    queue.sort(key=lambda u:0 if '.pdf' in u.lower()or '/downloads/'in u else 1)
    tmp=BASE/'source_metadata'/(row['id']+'_response.bin')
    for url in queue:
        if url in seen:continue
        seen.add(url);result=fetch(url,tmp);attempts.append(result)
        if result['status']!='received' or not tmp.exists():continue
        data=tmp.read_bytes()
        if data.startswith(b'%PDF-'):
            digest=hashlib.sha256(data).hexdigest()
            if row.get('sha256') and row['sha256']!=digest:
                row['previous_source_record']={k:row[k]for k in ('sha256','download_url','local_path','version_status','reading_scope')if k in row}
                row['reading_scope']='Newly retrieved version; prior selected-passage reading applies only to the previous source hash.'
                row.pop('file_verification',None)
            names=''.join(re.sub(r'[^A-Za-z0-9-]','',unicodedata.normalize('NFKD',a['family']).encode('ascii','ignore').decode())for a in row['authors'])or row['id']
            filename=f"{names}_MarketingScience{row['year']}_{row['id']}.pdf"
            if row.get('sha256')==digest and row.get('local_path','').endswith('.pdf'):
                filename=Path(row['local_path']).name
            dest=BASE/'readings'/filename;tmp.replace(dest)
            row.update(download_status='downloaded_pdf_pending_identity_check',local_path='readings/'+filename,download_url=result['final_url'],bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),version_status='Match to publication and manuscript version requires inspection')
            break
        text=data.decode('utf-8','replace')
        links=[]
        for tag in re.findall(r'<meta\b[^>]*>',text,re.I):
            if re.search(r'(citation_pdf_url|dc.identifier.*pdf)',tag,re.I):
                m=re.search(r'content\s*=\s*[\"\']([^\"\']+)',tag,re.I)
                if m:links.append(html.unescape(m.group(1)))
        for target in re.findall(r'href\s*=\s*[\"\']([^\"\']+)',text,re.I):
            if re.search(r'\.pdf(?:$|[?])|/bitstreams/[^/]+/download|/files/\d+/',target,re.I) and not re.search('privacy|policy|terms|copyright',target,re.I):links.append(html.unescape(target))
        if len(links)<=8:
            for link in links:
                u=urljoin(result['final_url'],link)
                if u not in seen and u not in queue:queue.append(u)
        time.sleep(.25)
    else:row['download_status']='public_fulltext_not_retrieved'
    row['access_attempts']=row.get('access_attempts',[])+attempts
    if tmp.exists():tmp.unlink()
    print(row['id'],row['download_status'],flush=True)
    return row

if __name__=='__main__':
    (BASE/'readings').mkdir(exist_ok=True)
    (BASE/'source_metadata').mkdir(exist_ok=True)
    path=BASE/'inventory.json';doc=json.loads(path.read_text())
    with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:
        futures={pool.submit(retrieve,r):i for i,r in enumerate(doc['records'])}
        for future in concurrent.futures.as_completed(futures):
            i=futures[future]
            try:doc['records'][i]=future.result()
            except Exception as e:doc['records'][i]['download_status']='retrieval_error';doc['records'][i]['retrieval_error']=type(e).__name__+': '+str(e)
            path.write_text(json.dumps(doc,indent=2,ensure_ascii=False)+'\n')
    print('Downloaded',sum(bool(r.get('local_path'))for r in doc['records']),flush=True)
