import {MAX_CHARS,normalize} from './core.mjs';

/** Read a browser File locally. This function never uploads its contents. */
export async function readLocalFile(file,progress=()=>{},cancelled=()=>false) {
  if(file.size>20*1024*1024)throw new Error('Choose a file smaller than 20 MB, or paste a selected excerpt.');
  let text,pdf,loadingTask;
  try {
    if(file.name.toLowerCase().endsWith('.pdf')) {
      const pdfjs=await import('./vendor/pdfjs/build/pdf.min.mjs');
      pdfjs.GlobalWorkerOptions.workerSrc=new URL('./vendor/pdfjs/build/pdf.worker.min.mjs',import.meta.url).href;
      loadingTask=pdfjs.getDocument({data:new Uint8Array(await file.arrayBuffer()),isEvalSupported:false,disableFontFace:true,cMapUrl:new URL('./vendor/pdfjs/cmaps/',import.meta.url).href,cMapPacked:true,standardFontDataUrl:new URL('./vendor/pdfjs/standard_fonts/',import.meta.url).href});
      pdf=await loadingTask.promise;
      if(pdf.numPages>100)throw new Error('This PDF exceeds 100 pages. Paste a selected excerpt and record its scope.');
      const pages=[];let total=0;
      for(let n=1;n<=pdf.numPages;n++) {
        if(cancelled())throw new Error('File reading canceled.');
        const page=await pdf.getPage(n),content=await page.getTextContent();let value='';
        for(const item of content.items)if('str'in item)value+=item.str+(item.hasEOL?'\n':' ');
        value=value.trim();total+=value.length;if(total>MAX_CHARS)throw new Error('The PDF exceeds the text limit. Paste a selected excerpt and record its scope.');
        if(value)pages.push(`[PDF page ${n}]\n${value}`);page.cleanup();progress(`Reading PDF page ${n} of ${pdf.numPages} locally…`);
      }
      text=pages.join('\n\n');if(text.replace(/\[PDF page \d+\]/g,'').trim().length<80)throw new Error('This PDF has too little extractable text. Use text recognition, then paste and check the result.');
    }else if(/\.(txt|md)$/i.test(file.name))text=await file.text();else throw new Error('Choose a PDF, .txt, or .md file.');
    if(text.length>MAX_CHARS)throw new Error('The file exceeds 240,000 characters. Paste a selected excerpt and record its scope.');
    return normalize(text);
  }finally{if(loadingTask)await loadingTask.destroy();}
}
