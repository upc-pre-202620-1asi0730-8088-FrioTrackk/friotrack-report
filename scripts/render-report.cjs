const {chromium}=require('playwright');
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url');
(async()=>{
 const repo=path.resolve(__dirname,'..');
 fs.mkdirSync(path.join(repo,'tmp'),{recursive:true});
 const browser=await chromium.launch({headless:true,...(process.env.CHROME_PATH?{executablePath:process.env.CHROME_PATH}:{})});
 const page=await browser.newPage({viewport:{width:1100,height:900}});
 await page.goto(pathToFileURL(path.join(repo,'report.html')).href,{waitUntil:'networkidle'});
 const stats=await page.evaluate(async()=>{
  await Promise.all([...document.images].map(i=>i.decode().catch(()=>null)));
  // Keep the published Markdown PNGs, and use vector originals for PDF zoom.
  for(const img of [...document.images]) {
   if(!['/revision-2026-11-11/','/architecture/av2/','/architecture/current/plantuml/'].some(folder=>img.getAttribute('src').includes(folder)))continue;
   img.src=img.getAttribute('src').replace(/\.png$/,'.svg');
   await img.decode();
   const figure=document.createElement('figure');figure.className='architecture-figure';
   if(img.getAttribute('src').includes('/current/plantuml/')&&img.naturalWidth/img.naturalHeight<1.2)figure.classList.add('architecture-portrait');
   const parent=img.parentElement;
   const preceding=parent.previousElementSibling;
   const intro=[];
   if(preceding?.matches('h3,h4'))intro.unshift(preceding);
   else if(preceding?.matches('p')){
    const heading=preceding.previousElementSibling;
    if(heading?.matches('h3,h4'))intro.push(heading,preceding);
    else if(heading?.matches('p')&&heading.children.length===1&&heading.firstElementChild?.matches('strong'))intro.push(heading,preceding);
    else if(preceding.children.length===1&&preceding.firstElementChild?.matches('strong'))intro.push(preceding);
    else if(preceding.querySelector('strong')&&preceding.textContent.startsWith('Detalle de'))intro.push(preceding);
   }
   const following=parent.nextElementSibling;
   parent.before(figure);
   for(const node of intro)figure.append(node);
   figure.append(img);
   const caption=document.createElement('figcaption');caption.textContent=img.alt;figure.append(caption);
   let description=following;
   for(let i=0;i<3&&description?.matches('p')&&!description.querySelector('img')&&description.textContent.length<1500&&!(description.children.length===1&&description.firstElementChild?.matches('strong'))&&!description.textContent.startsWith('Detalle de');i++){
    const next=description.nextElementSibling;figure.append(description);description=next;
   }
   if(!parent.textContent.trim()&&!parent.children.length)parent.remove();
  }
  const broken=[...document.images].filter(i=>!i.naturalWidth).map(i=>i.getAttribute('src'));
  for(const img of [...document.images].filter(i=>i.getAttribute('src').includes('/chapter-05/av2/'))) {
   if(img.closest('table'))continue;
   const parent=img.parentElement;
   const figure=document.createElement('figure');figure.className=img.alt.startsWith('Evidencia H-')?'heuristic-evidence':'execution-figure';
   parent.before(figure);figure.append(img);
   const caption=document.createElement('figcaption');caption.textContent=img.alt;figure.append(caption);
   if(!parent.textContent.trim()&&!parent.children.length)parent.remove();
  }
  for(const t of document.querySelectorAll('table')){
   const title=t.querySelector('thead')?.innerText||'';
   if(title.includes('Criterio específico'))t.classList.add('outcome-table');
   if(title.includes('Task Id') && title.includes('Task Description')) {
    t.classList.add('backlog');
    t.classList.add(t.querySelectorAll('thead th').length===8?'backlog-eight':'backlog-nine');
    const headers=[...t.querySelectorAll('thead th')];
    const weights=headers.map(h=>{
     const label=h.textContent.trim();
     if(label==='Story Id')return 9;
     if(label==='Story Title')return 12;
     if(label==='Task Id')return 7;
     if(label==='Task Title')return 14;
     if(label==='Task Description')return 25;
     if(label.startsWith('Estimation'))return 6;
     if(label==='Assigned To')return 13;
     if(label==='Status')return 6;
     return 22;
    });
    const total=weights.reduce((a,b)=>a+b,0);
    headers.forEach((h,i)=>h.style.width=(weights[i]/total*100)+'%');
    const taskIndex=headers.findIndex(h=>h.textContent.trim()==='Task Id');
    for(const row of t.rows)row.cells[taskIndex]?.classList.add('task-id');
   }
   if(title.includes('Criterios de Aceptación'))t.classList.add('stories');
  }
  for(const t of document.querySelectorAll('table.backlog')) {
   let first=t.previousElementSibling;
   while(first && !/^H[1-6]$/.test(first.tagName)) first=first.previousElementSibling;
   if(first && first.textContent.includes('Sprint Backlog')) {
    const wrapper=document.createElement('section');wrapper.className='backlog-section';first.before(wrapper);
    let node=first;while(node){const next=node.nextElementSibling;wrapper.append(node);if(node===t)break;node=next;}
   }
  }
  for(const first of [...document.querySelectorAll('div[align="center"]')]) {
   const img=first.querySelector('img');const next=first.nextElementSibling;
   if(img && /\/(user-persona|user-persona-segmento2)\.jpg$/.test(img.getAttribute('src')) && next?.querySelector('img')){
    const wrap=document.createElement('div');wrap.className='persona-composite';first.before(wrap);wrap.append(first,next);
   }
  }
  for(const caption of [...document.querySelectorAll('p')]) {
   if(!/^(?:(Figura|Tabla)\s+\d|Panel de)/.test(caption.textContent.trim()))continue;
   caption.classList.add('figure-caption');
   let next=caption.nextElementSibling;
   for(let i=0;i<3 && next;i++,next=next.nextElementSibling){
    if(next.matches('p') && !next.querySelector('img'))next.classList.add('figure-caption');
    else break;
   }
  }
  const registry=document.getElementById('registro-de-versiones-del-informe');
  if(registry){let next=registry.nextElementSibling;while(next&&!next.matches('table'))next=next.nextElementSibling;next?.classList.add('version-registry');}
  if(registry){const cover=document.createElement('section');cover.className='markdown-cover';document.body.prepend(cover);let node=cover.nextElementSibling;while(node&&node!==registry){const next=node.nextElementSibling;cover.append(node);node=next;}}
  const memberTable=document.querySelector('.markdown-cover table');
  if(memberTable){
   const members=document.createElement('div');members.className='cover-members';
   for(const row of memberTable.querySelectorAll('tr')){
    const cells=row.querySelectorAll('td');if(cells.length!==2)continue;
    const line=document.createElement('p');
    line.textContent=cells[1].textContent.trim()+' ('+cells[0].textContent.trim()+')';
    members.append(line);
   }
   memberTable.replaceWith(members);
  }
  const contents=document.getElementById('contenido');
  if(contents?.nextElementSibling?.matches('ul'))contents.nextElementSibling.classList.add('contents-list');
  for(const heading of [...document.querySelectorAll('h4')].filter(h=>/^H-0[123]\./.test(h.textContent))){
   const section=document.createElement('section');section.className='heuristic-finding';heading.before(section);
   let node=heading;
   while(node){const next=node.nextElementSibling;section.append(node);if(!next||/^H[1-4]$/.test(next.tagName))break;node=next;}
  }
  const summary=[...document.querySelectorAll('h4')].find(h=>h.textContent==='Resumen de hallazgos');
  if(summary&&summary.nextElementSibling?.matches('table')){
   const table=summary.nextElementSibling,group=document.createElement('section');group.className='keep-together';summary.before(group);group.append(summary,table);
  }
  for(const heading of [...document.querySelectorAll('h2')].filter(h=>/^5\.[45]\. Video/.test(h.textContent))){
   const group=document.createElement('section');group.className='keep-together';heading.before(group);
   let node=heading;while(node){const next=node.nextElementSibling;group.append(node);if(!next||/^H[12]$/.test(next.tagName))break;node=next;}
  }
  // PDF references must remain usable after downloading the report.
  const publicRepo='https://github.com/upc-pre-202620-1asi0730-8088-FrioTrackk/friotrack-report/';
  for(const link of document.querySelectorAll('a[href]')){
   const target=link.getAttribute('href');
   if(!target||target.startsWith('#')||/^[a-z][a-z0-9+.-]*:/i.test(target))continue;
   link.href=publicRepo+'blob/main/'+target.replace(/^\.\//,'');
  }
  return {broken,images:document.images.length,tables:document.querySelectorAll('table').length};
 });
 if(stats.broken.length) throw new Error('Broken images: '+JSON.stringify(stats.broken));
 if(process.argv.includes('--omit-cover')) {
  await page.locator('.markdown-cover').evaluate(cover=>cover.remove());
 }
 if(process.argv.includes('--preview-only')) {
  stats.contentsBreakBefore=await page.locator('#contenido').evaluate(h=>getComputedStyle(h).breakBefore);
  if(stats.contentsBreakBefore!=='page') throw new Error('The contents must begin on a new page');
  await page.evaluate(baseHref=>{const base=document.createElement('base');base.href=baseHref;document.head.prepend(base);},pathToFileURL(repo+path.sep).href);
  fs.writeFileSync(path.join(repo,'tmp/report-preview.html'),await page.content());
  stats.pdfCreated=false;
 } else {
  await page.pdf({path:path.join(repo,'tmp/report-body.pdf'),printBackground:true,preferCSSPageSize:true,tagged:true,outline:true});
 }
 fs.writeFileSync(path.join(repo,'tmp/report-render.json'),JSON.stringify(stats,null,2));
 console.log(JSON.stringify(stats)); await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
