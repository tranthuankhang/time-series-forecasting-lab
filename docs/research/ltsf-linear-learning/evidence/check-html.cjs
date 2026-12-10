const fs=require('node:fs'),path=require('node:path');
const {pathToFileURL,fileURLToPath}=require('node:url');
const {execFileSync}=require('node:child_process');
const {chromium}=require('C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1209-891-0_26.1209.891.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/playwright');
const root=path.join(__dirname,'..'),url=pathToFileURL(path.join(root,'index.html')).href;
const manifest=JSON.parse(fs.readFileSync(path.join(__dirname,'guided-structure.json'),'utf8'));
const sourceTree=JSON.parse(fs.readFileSync(path.join(__dirname,'paper-structure.json'),'utf8'));
const appendixTree=JSON.parse(fs.readFileSync(path.join(__dirname,'appendix-structure.json'),'utf8'));
const norm=s=>String(s).replace(/\s+/g,' ').trim();
const normativeHeadings=sourceTree.headings.map(h=>({id:'paper-'+h.id,original:h.originalEnglish,parent:h.parent?'paper-'+h.parent:null,level:h.level,pages:h.pages}));
const sourceTreeChecks=normativeHeadings.map(h=>{const e=manifest.entries.find(e=>e.id===h.id);return{id:h.id,match:!!e&&norm(e.original)===norm(h.original)&&e.level===h.level&&(e.parent||null)===h.parent&&JSON.stringify(e.pages)===JSON.stringify(h.pages)}});
const appendixChecks=appendixTree.items.map(h=>{const e=manifest.entries.find(e=>e.id===h.id);return{id:h.id,match:!!e&&norm(e.original)===norm(h.original)&&(e.parent||null)===(h.parent||null)&&e.kind==='appendix-heading'&&e.pages.includes(h.pagePhysical)}});
const sourceHashes=[sourceTree.source,appendixTree.source].map(s=>{const file=path.resolve(root,'../../..',s.file||s.pdf);const actual=require('node:crypto').createHash('sha256').update(fs.readFileSync(file)).digest('hex');return{file,expected:s.sha256,actual,match:actual===s.sha256}});
(async()=>{
 const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 const requests=[],errors=[],modes=[];
 for(const javaScriptEnabled of [false,true]){
  const context=await browser.newContext({offline:true,javaScriptEnabled,viewport:{width:1280,height:900},reducedMotion:'reduce'});
  const page=await context.newPage();page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});page.on('pageerror',e=>errors.push(e.message));
  await page.goto(url);await page.waitForTimeout(100);
  let staticInfo=await page.evaluate(m=>{
   const ids=[...document.querySelectorAll('[id]')].map(e=>e.id);
   const duplicates=ids.filter((id,i)=>ids.indexOf(id)!==i);
   const missingAnchors=[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.hash);
   const entries=m.entries.map(e=>{
    const stop=document.getElementById(e.id),a=document.querySelector('.paper-toc a[data-entry="'+e.id+'"]');
    const parentLi=a?.closest('li')?.parentElement?.closest('li');
    const actualParent=parentLi?.querySelector(':scope > a[data-entry]')?.dataset.entry||null;
    const pager=stop?.querySelector(':scope > .section-pager');
    const ownHeading=stop?.querySelector(':scope > h2, :scope > h3, :scope > h4');
    const headingMatches=!!ownHeading&&ownHeading.textContent.replace(/\s+/g,' ').includes(e.original.replace(/\s+/g,' '));
    const position=m.formalOrder.indexOf(e.id);
    return{id:e.id,exists:!!stop,readingStop:!!stop?.classList.contains('reading-stop'),headingMatches,toc:!!a,tocEnglish:!!a?.textContent.includes(e.original),tocVietnamese:!!a?.textContent.includes(e.vi),expectedParent:e.parent||null,actualParent,paragraphLabel:e.kind!=='paragraph'||a?.textContent.includes('Mốc đoạn'),pager:position<0||!!pager,prev:position<=0||!!pager?.querySelector('a[rel="prev"][href="#'+m.formalOrder[position-1]+'"]'),next:position<0||position===m.formalOrder.length-1||!!pager?.querySelector('a[rel="next"][href="#'+m.formalOrder[position+1]+'"]')};
   });
   const pdfLinks=[...document.querySelectorAll('a[href]')].filter(a=>/\.pdf(?:#|\?|$)/i.test(a.getAttribute('href'))&&!/^https?:/i.test(a.getAttribute('href'))).map(a=>({href:a.href,raw:a.getAttribute('href'),target:a.target}));
   return{lang:document.documentElement.lang,title:document.title,duplicates,missingAnchors,entries,pdfLinks,images:[...document.images].map(i=>({alt:i.alt,loaded:i.complete&&i.naturalWidth>0})),math:document.querySelectorAll('.katex').length,mathErrors:document.querySelectorAll('.katex-error').length,table2Count:document.querySelectorAll('#bang2-daydu').length,slideIds:Array.from({length:10},(_,i)=>({id:'slide-'+(i+1),exists:!!document.getElementById('slide-'+(i+1)),backlinks:document.getElementById('slide-'+(i+1))?.nextElementSibling?.classList.contains('slide-backlinks')})),routes:[...document.querySelectorAll('.routes a')].map(a=>({text:a.textContent,hash:a.hash}))};
  },manifest);
  const pdfPages=new Map(),pdfProblems=[];
  for(const link of staticInfo.pdfLinks){
   try{
    const u=new URL(link.href);
    // URL.pathname preserves drive and percent escapes; fileURLToPath handles Windows drives.
    const resolved=fileURLToPath(link.href.split('#')[0].split('?')[0]);
    if(!fs.existsSync(resolved)){pdfProblems.push({href:link.raw,problem:'file-missing'});continue;}
    if(link.target!=='_blank')pdfProblems.push({href:link.raw,problem:'PDF does not open new tab'});
    const pageMatch=/^#page=(\d+)(?:&.*)?$/.exec(u.hash);
    if(!pageMatch){pdfProblems.push({href:link.raw,problem:'missing or invalid page anchor'});continue;}
    if(!pdfPages.has(resolved))pdfPages.set(resolved,Number(execFileSync('python',['-c','import pymupdf,sys; print(len(pymupdf.open(sys.argv[1])))',resolved],{encoding:'utf8'}).trim()));
    if(Number(pageMatch[1])<1||Number(pageMatch[1])>pdfPages.get(resolved))pdfProblems.push({href:link.raw,problem:'page out of range'});
   }catch(e){pdfProblems.push({href:link.raw,problem:e.message});}
  }
  // Both paths are real in-page links; exercise pointer and keyboard activation.
  await page.locator('.routes a[href="#luot-1"]').click();const firstRoute=await page.evaluate(()=>location.hash==='#luot-1');
  await page.locator('.routes a[href="#luot-2"]').focus();await page.keyboard.press('Enter');const secondRoute=await page.evaluate(()=>location.hash==='#luot-2');
  const question=page.locator('main details').first();let disclosures={count:await page.locator('main details').count()};
  if(disclosures.count){
   if(await question.evaluate(e=>e.open))await question.locator('summary').click();
   await question.locator('summary').click();disclosures.mouseOpened=await question.evaluate(e=>e.open);
   await question.locator('summary').focus();await page.keyboard.press('Enter');disclosures.keyboardClosed=await question.evaluate(e=>!e.open);
   await question.locator('summary').focus();await page.keyboard.press('Space');disclosures.keyboardOpened=await question.evaluate(e=>e.open);
  }
  const details=page.locator('details');for(let i=0;i<await details.count();i++)if(!await details.nth(i).evaluate(e=>e.open))await details.nth(i).locator('summary').click();
  const sizes=[];
  for(const width of [320,360,390,1280]){
   await page.setViewportSize({width,height:900});
   sizes.push(await page.evaluate(()=>({viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth,closedDisclosures:[...document.querySelectorAll('details')].filter(e=>!e.open).length,wideEquations:[...document.querySelectorAll('.equation')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).length,wideTableFrames:[...document.querySelectorAll('.table-wrap')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).length})));
  }
  let currentLocation=null,pdfClick=null;
  if(javaScriptEnabled){
   const target=manifest.entries.find(e=>e.kind==='paragraph')||manifest.entries[0];
   await page.setViewportSize({width:1280,height:900});
   await page.locator('.paper-toc a[data-entry="'+target.id+'"]').click();await page.waitForTimeout(200);
   currentLocation=await page.evaluate(e=>({id:e.id,breadcrumb:document.getElementById('current-breadcrumb').textContent,expected:e.breadcrumb||e.original+' — '+e.vi,pdfRaw:document.getElementById('current-pdf').getAttribute('href'),expectedPdf:e.pdfHref,active:document.querySelector('[data-entry="'+e.id+'"]').getAttribute('aria-current')}),target);
   const expectedPdf=await page.locator('#current-pdf').getAttribute('href');
   try{
    const popupPromise=page.waitForEvent('popup',{timeout:10000});await page.locator('#current-pdf').click();const popup=await popupPromise;
    await popup.waitForTimeout(800);const observed=popup.url();const expected=new URL(expectedPdf,url).href;
    pdfClick={expected,observed,fileAndPageHashMatched:observed===expected,scope:'Verified opened local PDF URL and requested page fragment; not an assertion about viewer zoom or visual page rendering'};
    await popup.close();
   }catch(e){pdfClick={expected:new URL(expectedPdf,url).href,observed:null,fileAndPageHashMatched:false,problem:e.message};}
  }
  await page.setViewportSize({width:1280,height:900});await page.goto(url+'#luot-2');await page.screenshot({path:path.join(__dirname,javaScriptEnabled?'html-desktop.png':'html-noscript.png')});
  if(javaScriptEnabled){await page.setViewportSize({width:390,height:900});await page.goto(url+'#'+(manifest.entries.find(e=>e.kind==='paragraph')||manifest.entries[0]).id);await page.screenshot({path:path.join(__dirname,'html-mobile-math.png')});await page.setViewportSize({width:1280,height:900});await page.goto(url+'#lo-trinh-slide');await page.screenshot({path:path.join(__dirname,'html-slide-route.png')});}
  const entryPass=staticInfo.entries.every(e=>e.exists&&e.readingStop&&e.headingMatches&&e.toc&&e.tocEnglish&&e.tocVietnamese&&e.actualParent===e.expectedParent&&e.paragraphLabel&&e.pager&&e.prev&&e.next);
  const modePass=entryPass&&staticInfo.lang==='vi'&&!staticInfo.duplicates.length&&!staticInfo.missingAnchors.length&&!staticInfo.mathErrors&&staticInfo.images.every(i=>i.loaded)&&staticInfo.table2Count===1&&staticInfo.slideIds.every(s=>s.exists&&s.backlinks)&&!pdfProblems.length&&firstRoute&&secondRoute&&(!disclosures.count||(disclosures.mouseOpened&&disclosures.keyboardClosed&&disclosures.keyboardOpened))&&sizes.every(s=>s.scrollWidth===s.viewport&&!s.closedDisclosures&&!s.wideEquations&&!s.wideTableFrames)&&(!javaScriptEnabled||(currentLocation.breadcrumb===currentLocation.expected&&currentLocation.pdfRaw===currentLocation.expectedPdf&&currentLocation.active==='location'&&pdfClick.fileAndPageHashMatched));
  modes.push({javaScriptEnabled,...staticInfo,pdfProblems,firstRoute,secondRoute,disclosures,sizes,currentLocation,pdfClick,status:modePass?'pass':'fail'});
  await context.close();
 }
 const report={sourceTreeChecks,appendixChecks,sourceHashes,modes,networkRequests:requests,pageErrors:errors,offline:true,browser:'Chrome headless via Playwright; JS enabled and disabled',status:sourceTreeChecks.every(c=>c.match)&&appendixChecks.every(c=>c.match)&&sourceHashes.every(c=>c.match)&&modes.every(m=>m.status==='pass')&&!requests.length&&!errors.length?'pass':'fail'};
 fs.writeFileSync(path.join(__dirname,'html-check.json'),JSON.stringify(report,null,2));console.log(JSON.stringify({status:report.status,modes:modes.map(m=>({javaScriptEnabled:m.javaScriptEnabled,status:m.status,pdfProblems:m.pdfProblems,failedEntries:m.entries.filter(e=>!e.exists||!e.readingStop||!e.toc||!e.tocEnglish||!e.tocVietnamese||e.actualParent!==e.expectedParent||!e.paragraphLabel||!e.pager||!e.prev||!e.next),missingAnchors:m.missingAnchors,duplicates:m.duplicates,sizes:m.sizes,currentLocation:m.currentLocation,pdfClick:m.pdfClick})),networkRequests:requests,pageErrors:errors}));
 await browser.close();if(report.status!=='pass')process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
