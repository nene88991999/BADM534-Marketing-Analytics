import {readLocalFile} from './read-file.mjs';
import {MAX_CHARS,FIELDS,ACTIONS,SOURCES,EXAMPLES,analyze,normalize,blankAssessment,makePrompt,parseLLM,parseSession,report} from './core.mjs';
const $=id=>document.getElementById(id);
const steps=['evidence','people','principles','objections','judgment','llm'];
let session=null,analysis=null,step=0,fileGeneration=0;
const el=(tag,text,cls)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=text;if(cls)n.className=cls;return n;};
const message=(text,error=false)=>{ $('error').hidden=!error;$('error').textContent=error?text:'';$('status').textContent=error?'':text;if(error)$('error').scrollIntoView({block:'center'}); };
function confirmChange(text) {
  return new Promise(resolve=>{
    const d=$('confirm-dialog');$('confirm-message').textContent=text;
    const finish=value=>{d.close();resolve(value);};
    $('confirm-yes').onclick=()=>finish(true);$('confirm-no').onclick=()=>finish(false);
    d.oncancel=e=>{e.preventDefault();finish(false);};d.showModal();$('confirm-no').focus();
  });
}
function download(name,text,type='text/plain') {
  const url=URL.createObjectURL(new Blob([text],{type})),link=el('a');link.href=url;link.download=name;document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
}
function count(){const t=normalize($('article-text').value);$('word-count').textContent=`${t?t.split(/\s+/).length.toLocaleString():0} words`;}
function readArticle(){return {title:$('article-title').value.trim(),citation:$('article-citation').value.trim(),text:normalize($('article-text').value)};}
function setArticle(a){$('article-title').value=a.title;$('article-citation').value=a.citation;$('article-text').value=a.text;count();}
function refresh(){if(!session)return;const n=FIELDS.filter(([k])=>session.assessment.fields[k].trim()).length;$('progress').textContent=`${n} of ${FIELDS.length} written responses`;const r=report(session,analysis);$('report-preview').textContent=r;$('print-output').textContent=r;}
function go(index,focus=true){step=Math.max(0,Math.min(steps.length-1,index));for(const [i,s] of steps.entries()){$(`stage-${s}`).hidden=i!==step;const b=document.querySelector(`[data-step="${s}"]`);if(i===step)b.setAttribute('aria-current','step');else b.removeAttribute('aria-current');}$('previous').disabled=step===0;$('next').hidden=step===steps.length-1;$('step-label').textContent=`${step+1} of ${steps.length}`;refresh();if(focus)$(`heading-${steps[step]}`).focus();}
function quote(e){const q=el('blockquote',undefined,'quote');q.append(document.createTextNode(e.quote));q.append(el('cite',`${e.paragraph} · Exact excerpt of the supplied text`));return q;}
function renderCues(){
  $('cues').replaceChildren();
  if(!analysis.findings.length)$('cues').append(el('p','No keyword categories matched. Use the questions below and examine the full argument; the absence of a cue supplies no ethical conclusion.','note'));
  for(const [i,f]of analysis.findings.entries()){
    const card=el('details',undefined,'cue');card.open=i===0;
    const sum=el('summary'),title=el('span',f.title);title.prepend(el('span','Reading cue','tag'));sum.append(title);card.append(sum,el('p',f.question));f.evidence.forEach(e=>card.append(quote(e)));
    const dl=el('dl');for(const [k,label] of [['premise','Possible Normative Premise'],['people','Personal Position to Investigate'],['alternative','Alternative to Examine'],['reply','Strongest Reply to Examine']])dl.append(el('dt',label),el('dd',f[k]));card.append(dl);$('cues').append(card);
  }
  $('paragraphs').replaceChildren();for(const p of analysis.paragraphs){const n=el('p',undefined,'source-paragraph');n.append(el('strong',p.id),document.createTextNode(p.text));$('paragraphs').append(n);}
}
function renderFields(){
  const mapping={evidence:['decision','scope'],principles:['principle','alternative','facts','norm'],objections:['complaint','reply','comparison'],judgment:['judgment','revision']};
  for(const [stage,keys]of Object.entries(mapping)){
    const container=$(`fields-${stage}`);container.replaceChildren();
    for(const key of keys){const [,label,hint]=FIELDS.find(f=>f[0]===key),wrap=el('div',undefined,'field'),l=el('label',label);l.htmlFor=`field-${key}`;const p=el('p',hint,'hint');p.id=`hint-${key}`;const t=el('textarea');t.id=`field-${key}`;t.rows=4;t.maxLength=16000;t.setAttribute('aria-describedby',p.id);t.value=session.assessment.fields[key];t.addEventListener('input',()=>{session.assessment.fields[key]=t.value;refresh();});wrap.append(l,p,t);container.append(wrap);}
  }
  $('action').replaceChildren();for(const a of ACTIONS){const o=el('option',a);o.value=a;$('action').append(o);}$('action').value=session.assessment.action;
}
function renderPeople(){
  $('people').replaceChildren();
  session.assessment.people.forEach((p,i)=>{
    const card=el('div',undefined,'person'),top=el('div',undefined,'person-top'),remove=el('button','Remove','remove');remove.type='button';remove.setAttribute('aria-label',`Remove personal position ${i+1}`);remove.onclick=async()=>{if(Object.values(p).some(Boolean)&&!await confirmChange('Remove this position and its responses?'))return;session.assessment.people.splice(i,1);renderPeople();refresh();};top.append(el('h3',`Position ${i+1}`),remove);card.append(top);
    for(const [key,label]of [['position','Person and Relevant Circumstances'],['burden','Burden Under the Proposed Principle'],['alternative','Burden Under the Alternative'],['evidence','Supporting Passage or Missing Information']]){const l=el('label',label),t=el(key==='position'?'input':'textarea');t.id=`person-${i}-${key}`;l.htmlFor=t.id;t.value=p[key];t.maxLength=4000;if(key!=='position')t.rows=2;t.addEventListener('input',()=>{p[key]=t.value;refresh();});card.append(l,t);}
    $('people').append(card);
  });
  $('add-person').disabled=session.assessment.people.length>=12;
}
function renderLLM(){
  $('prompt-preview').value=makePrompt(session.article);$('llm-result').replaceChildren();
  if(!session.llm)return;
  const l=session.llm,card=el('div',undefined,'llm-card');card.append(el('h3','Imported Suggestions'),el('p','Every imported quotation matches its paragraph. Interpretations, omitted evidence, and moral premises still require your review.','note'),el('p',l.summary));
  for(const f of l.findings)card.append(quote(f),el('p',f.interpretation));
  const details=el('details'),sum=el('summary','Read the Proposed Assessment');details.append(sum);for(const [k,label]of FIELDS)details.append(el('h3',label),el('p',l.fields[k]||'No suggestion supplied.'));details.append(el('p',`Proposed action: ${l.action}`));for(const p of l.people)details.append(el('h3',p.position||'Position to Specify'),el('p',`Under the proposed principle: ${p.burden}`),el('p',`Under the alternative: ${p.alternative}`),el('p',`Evidence: ${p.evidence}`));card.append(details);
  const adopt=el('button','Use as My Working Assessment','secondary');adopt.type='button';adopt.onclick=async()=>{if(!await confirmChange('Replace your written assessment and personal positions with these LLM suggestions? Save your session first if you want to retain your current responses.'))return;session.assessment={fields:{...l.fields},action:l.action,people:l.people.map(p=>({...p}))};session.origin='llm-assisted';renderFields();renderPeople();refresh();go(2);message('LLM suggestions are now your working assessment. Review each premise and give your own judgment.');};card.append(adopt);$('llm-result').append(card);
}
function launch(s){session=s;analysis=analyze(s.article.text);$('entry').hidden=true;$('workspace').hidden=false;$('current-title').textContent=s.article.title||'Untitled Article';$('article-meta').textContent=`${analysis.words.toLocaleString()} words · ${analysis.paragraphs.length} paragraphs · ${analysis.findings.length} reading cues`;$('llm-response').value='';renderCues();renderFields();renderPeople();renderLLM();go(0);$('workspace').scrollIntoView({block:'start'});}
$('article-form').addEventListener('submit',async e=>{e.preventDefault();try{const a=readArticle();analyze(a.text);if(session&&a.text!==session.article.text&&!await confirmChange('The article changed. Start a fresh assessment? Save the current session first to retain its responses.'))return;const s=session&&a.text===session.article.text?{...session,article:a}:{format:'scanlon-session',version:1,article:a,assessment:blankAssessment(),llm:null,origin:'student'};launch(s);message('Reading cues are ready. Examine the source context, then develop your assessment.');}catch(e){message(e.message,true);}});
$('article-text').addEventListener('input',()=>{fileGeneration++;$('analyze').disabled=false;count();});
document.querySelectorAll('[data-example]').forEach(b=>b.onclick=async()=>{if($('article-text').value.trim()&&!await confirmChange('Replace the text in the article form with this synthetic example?'))return;fileGeneration++;$('analyze').disabled=false;setArticle(EXAMPLES[b.dataset.example]);message('Synthetic example loaded. Choose “Examine the Article” to begin.');$('article-title').focus();});
$('article-file').addEventListener('change',async e=>{
  const file=e.target.files[0];if(!file)return;const generation=++fileGeneration;
  if(file.size>20*1024*1024){message('Choose a file smaller than 20 MB, or paste a selected excerpt.',true);e.target.value='';return;}
  if($('article-text').value.trim()&&!await confirmChange('Replace the text in the article form with this file?')){e.target.value='';return;}
  $('analyze').disabled=true;message('Reading the file locally…');
  try{
    const text=await readLocalFile(file,text=>{if(generation===fileGeneration)message(text);},()=>generation!==fileGeneration);
    if(generation!==fileGeneration)return;
    if(text.length>MAX_CHARS)throw new Error('The file exceeds 240,000 characters. Paste a selected excerpt and record its scope.');
    $('article-text').value=normalize(text);if(!$('article-title').value)$('article-title').value=file.name.replace(/\.[^.]+$/,'').slice(0,400);count();message('File text loaded locally. Check its order and completeness, then examine the article.');
  }catch(err){if(generation===fileGeneration)message(err?.name==='PasswordException'?'This PDF is password protected. Use an accessible text copy.':`Could not read the file. ${err.message||'Try an accessible text copy.'}`,true);}
  finally{if(generation===fileGeneration)$('analyze').disabled=false;e.target.value='';}
});
$('session-file').addEventListener('change',async e=>{const f=e.target.files[0];if(!f)return;try{if(f.size>2*1024*1024)throw new Error('The session exceeds 2 MB.');const s=parseSession(await f.text());if(($('article-text').value.trim()||session)&&!await confirmChange('Replace the current work with this saved session?'))return;fileGeneration++;$('analyze').disabled=false;setArticle(s.article);launch(s);message('Saved session restored on this device.');}catch(err){message(err.message,true);}finally{e.target.value='';}});
$('restore-paste').onclick=async()=>{try{const s=parseSession($('session-json').value);if(($('article-text').value.trim()||session)&&!await confirmChange('Replace the current work with this saved session?'))return;fileGeneration++;$('analyze').disabled=false;setArticle(s.article);launch(s);$('session-json').value='';message('Saved session restored on this device.');}catch(err){message(err.message,true);}};
$('edit-article').onclick=()=>{setArticle(session.article);$('workspace').hidden=true;$('entry').hidden=false;$('article-text').focus();message('Editing the article text starts a fresh assessment. Title and citation changes preserve your responses.');};
$('start-over').onclick=async()=>{if(!await confirmChange('Clear the article and assessment from this page? Export a session first if you want to keep your work.'))return;fileGeneration++;session=null;analysis=null;setArticle({title:'',citation:'',text:''});$('entry').hidden=false;$('workspace').hidden=true;$('llm-response').value='';$('prompt-preview').value='';$('llm-result').replaceChildren();$('paragraphs').replaceChildren();$('cues').replaceChildren();$('report-preview').textContent='';$('print-output').textContent='';for(const s of ['evidence','principles','objections','judgment'])$(`fields-${s}`).replaceChildren();$('people').replaceChildren();$('action').replaceChildren();$('session-json').value='';$('current-title').textContent='';$('article-meta').textContent='';$('analyze').disabled=false;message('The page has been cleared.');$('article-title').focus();};
document.querySelectorAll('[data-step]').forEach(b=>b.onclick=()=>go(steps.indexOf(b.dataset.step)));
$('previous').onclick=()=>go(step-1);$('next').onclick=()=>go(step+1);
$('add-person').onclick=()=>{session.assessment.people.push({position:'',burden:'',alternative:'',evidence:''});renderPeople();refresh();$(`person-${session.assessment.people.length-1}-position`).focus();};
$('action').onchange=e=>{session.assessment.action=e.target.value;refresh();};
$('save-session').onclick=()=>download('scanlon-session.json',JSON.stringify(session,null,2),'application/json');
$('export-report').onclick=$('download-report').onclick=()=>download('scanlon-assessment.md',report(session,analysis),'text/markdown');
$('print-report').onclick=()=>{refresh();window.print();};
$('copy-prompt').onclick=async()=>{try{await navigator.clipboard.writeText(makePrompt(session.article));message('Prompt copied. Review what you share with your chosen LLM.');}catch{$('prompt-preview').closest('details').open=true;$('prompt-preview').focus();$('prompt-preview').select();message('Clipboard access was unavailable. Select and copy the visible prompt, or download it.');}};
$('download-prompt').onclick=()=>download('scanlon-llm-prompt.txt',makePrompt(session.article));
$('import-llm').onclick=()=>{try{session.llm=parseLLM($('llm-response').value,session.article);renderLLM();refresh();message('Response imported. Quoted excerpts match the supplied text; assess the interpretations before adopting them.');}catch(e){message(e.message,true);}};
const list=el('ul');for(const [title,url]of SOURCES){const li=el('li'),a=el('a',title);a.href=url;li.append(a);list.append(li);}$('source-links').append(list);
window.addEventListener('beforeunload',e=>{if(session||$('article-text').value.trim()){e.preventDefault();e.returnValue='';}});
