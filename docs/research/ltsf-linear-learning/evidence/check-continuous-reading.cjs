const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict');
const {pathToFileURL}=require('node:url');
const {chromium}=require('C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1209-891-0_26.1209.891.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/playwright');
const root=path.resolve(__dirname,'..');
const manifest=JSON.parse(fs.readFileSync(path.join(__dirname,'guided-structure.json'),'utf8'));
(async()=>{
 const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 const context=await browser.newContext({offline:true,javaScriptEnabled:false,viewport:{width:1280,height:900}});
 const page=await context.newPage(),requests=[];
 page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});
 await page.goto(pathToFileURL(path.join(root,'index.html')).href);
 const result=await page.evaluate(m=>{
  const ids=[...document.querySelectorAll('[id]')].map(e=>e.id),text=document.querySelector('.reading').innerText;
  return {
   duplicateIds:ids.filter((id,i)=>ids.indexOf(id)!==i),
   missingAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(decodeURIComponent(a.hash.slice(1)))).map(a=>a.hash),
   formalSections:m.formalOrder.map(id=>({id,exists:!!document.getElementById(id),heading:!!document.getElementById(id)?.querySelector(':scope > h2,:scope > h3')})),
   tocCount:document.querySelectorAll('.paper-toc a').length,
   tocCollapsed:!document.querySelector('.layout>aside details').open,
   paragraphTocCount:document.querySelectorAll('.paper-toc .kind-paragraph').length,
   readingCues:(text.match(/Đọc từ/g)||[]).length,
   unwantedLabels:['Mốc đọc đoạn','Mã điều hướng','Đang đọc:','Đây là nhãn/đầu đoạn'].filter(t=>text.includes(t)),
   images:[...document.images].map(i=>({loaded:i.complete&&i.naturalWidth>0,embedded:i.src.startsWith('data:')})),
   math:document.querySelectorAll('.katex').length,mathErrors:document.querySelectorAll('.katex-error').length,
   slideNotes:[...document.querySelectorAll('.presenter-note')].map(e=>({id:e.id,bold:!!e.querySelector('strong'),note:e.textContent.includes('Lưu ý khi nói slide')})),
   bigSlideCallouts:document.querySelectorAll('.slide-callout').length,
   tables:document.querySelectorAll('#bang2-daydu').length,
   questionsAtEnd:!!document.querySelector('details#tu-kiem-tra'),
   scripts:document.scripts.length,
  };
 },manifest);
 assert.deepEqual(result.duplicateIds,[]);assert.deepEqual(result.missingAnchors,[]);
 assert(result.formalSections.every(e=>e.exists&&e.heading));
 assert.equal(result.tocCount,manifest.formalOrder.length);assert(result.tocCollapsed);assert.equal(result.paragraphTocCount,0);
 assert.deepEqual(result.unwantedLabels,[]);assert(result.images.every(i=>i.loaded&&i.embedded));
 assert.equal(result.mathErrors,0);assert(result.math>200);assert.equal(result.slideNotes.length,10);
 assert(result.slideNotes.every(e=>e.bold&&e.note),JSON.stringify(result.slideNotes));assert.equal(result.bigSlideCallouts,0);assert.equal(result.tables,1);assert.equal(result.scripts,0);
 const widths=[];
 await page.evaluate(()=>document.querySelectorAll('details').forEach(d=>d.open=true));
 for(const width of [320,360,390,768,1280]){
  await page.setViewportSize({width,height:900});
  const overflow=await page.evaluate(()=>document.documentElement.scrollWidth-innerWidth);
  widths.push({width,overflow});assert.equal(overflow,0);
 }
 await page.setViewportSize({width:1280,height:900});
 await page.goto(pathToFileURL(path.join(root,'index.html')).href+'#paper-intro-dms');
 await page.screenshot({path:path.join(__dirname,'continuous-desktop.png')});
 const slideRoutes=[];
 for(let n=1;n<=10;n++){
  await page.goto(pathToFileURL(path.join(root,'index.html')).href+'#slide-'+n);
  const visible=await page.locator('#slide-'+n).isVisible();
  slideRoutes.push({slide:n,visible});assert(visible);
 }
 await page.setViewportSize({width:390,height:844});
 await page.goto(pathToFileURL(path.join(root,'index.html')).href+'#paper-intro-dms');
 await page.screenshot({path:path.join(__dirname,'continuous-mobile.png')});
 assert.deepEqual(requests,[]);
 const ranges=JSON.parse(fs.readFileSync(path.join(__dirname,'reading-ranges.json'),'utf8'));
 assert.equal(ranges.length,39);assert(ranges.every(r=>r.startFound&&r.endFound));
 const report={status:'pass',layout:'Continuous reading replaces the previous two-route guided interface at user request.',offline:true,javaScriptEnabled:false,...result,widths,slideRoutes,networkRequests:requests,rangePairsVerified:39,limits:'This checks layout, anchors, source-section presence and previously verified boundary receipts. No forecasting experiments were run.'};
 fs.writeFileSync(path.join(__dirname,'continuous-html-check.json'),JSON.stringify(report,null,2));
 console.log(JSON.stringify(report));await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});

