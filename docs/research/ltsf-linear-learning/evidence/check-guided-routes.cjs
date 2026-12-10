const fs=require('node:fs'),path=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require('C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1209-891-0_26.1209.891.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/playwright');
const root=path.resolve(__dirname,'..'),url=pathToFileURL(path.join(root,'index.html')).href;
const manifest=JSON.parse(fs.readFileSync(path.join(__dirname,'guided-structure.json'),'utf8'));
(async()=>{
 const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 const context=await browser.newContext({offline:true,viewport:{width:1280,height:900},reducedMotion:'reduce'});
 const page=await context.newPage(),requests=[],errors=[];page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});page.on('pageerror',e=>errors.push(e.message));
 await page.goto(url);
 const orientation=[];
 for(const e of manifest.orientation){
  await page.locator('#luot-1 a[href="#'+e.target+'"]').first().click();
  const result=await page.evaluate(id=>({id,hash:location.hash,targetExists:!!document.getElementById(id),sourceLabel:document.getElementById(id).textContent.includes('Đang đọc:')}),e.target);
  orientation.push({...result,pass:result.hash==='#'+e.target&&result.targetExists&&result.sourceLabel});
 }
 await page.locator('#luot-1 a[href="#paper-abstract"]').first().click();
 const deep=[];
 for(const [i,id]of manifest.formalOrder.entries()){
  const actual=await page.evaluate(()=>location.hash);
  const heading=await page.locator('#'+id).locator(':scope > h2,:scope > h3').first().textContent();
  deep.push({id,hash:actual,heading,pass:actual==='#'+id&&heading.includes(manifest.entries.find(e=>e.id===id).original)});
  if(i<manifest.formalOrder.length-1)await page.locator('#'+id+' > .section-pager a[rel="next"]').click();
 }
 const slides=[];
 for(let n=1;n<=10;n++){
  await page.locator('.routes a[href="#lo-trinh-slide"]').click();
  await page.locator('.slide-nav a[href="#slide-'+n+'"]').click();
  const slideHash=await page.evaluate(()=>location.hash),target=manifest.slideMap[String(n)][0];
  await page.locator('#slide-'+n+' + .slide-backlinks a[href="#'+target+'"]').click();
  const sourceHash=await page.evaluate(()=>location.hash);
  slides.push({slide:n,slideHash,sourceHash,target,pass:slideHash==='#slide-'+n&&sourceHash==='#'+target});
 }
 const pdfs=[];
 for(const [id,pageNo]of [['paper-abstract',1],['paper-quantitative',4],['app-d3',13]]){
  const a=page.locator('#'+id+' a[href$=".pdf#page='+pageNo+'"]').first();
  const href=await a.getAttribute('href'),expected=new URL(href,url).href;
  const popupPromise=page.waitForEvent('popup');await a.click();const popup=await popupPromise;await popup.waitForTimeout(600);
  pdfs.push({id,page:pageNo,expected,opened:popup.url(),pass:popup.url()===expected});await popup.close();
 }
 const support=[];
 for(const [id,label]of [['luot-1','Lượt 1'],['lo-trinh-slide','Luyện thuyết trình'],['doi-chieu','Đối chiếu']]){
  await page.locator('a[href="#'+id+'"]').first().click();await page.waitForTimeout(150);
  support.push(await page.evaluate(({id,label})=>({id,label,text:document.getElementById('current-breadcrumb').textContent,pdfHidden:document.getElementById('current-pdf').hidden,pass:document.getElementById('current-breadcrumb').textContent.includes(label)&&document.getElementById('current-pdf').hidden}),{id,label}));
 }
 const callouts=await page.locator('main .slide-callout').evaluateAll(nodes=>({count:nodes.length,allStatic:nodes.every(n=>getComputedStyle(n).position==='static'&&getComputedStyle(n).maxHeight==='none')}));
 await page.goto(url+'#luot-1');await page.waitForTimeout(150);await page.screenshot({path:path.join(__dirname,'guided-orientation.png')});
 await page.goto(url+'#paper-dlinear');await page.waitForTimeout(150);await page.screenshot({path:path.join(__dirname,'guided-method-desktop.png')});
 await page.setViewportSize({width:390,height:900});await page.goto(url+'#paper-dlinear');await page.waitForTimeout(150);await page.screenshot({path:path.join(__dirname,'guided-method-mobile.png')});
 const report={orientation,deep,slides,pdfs,support,callouts,networkRequests:requests,pageErrors:errors,offline:true,pdfScope:'Actual opened local file and requested #page fragment, not visual confirmation of PDF viewer zoom.',status:[...orientation,...deep,...slides,...pdfs,...support].every(x=>x.pass)&&callouts.allStatic&&!requests.length&&!errors.length?'pass':'fail'};
 fs.writeFileSync(path.join(__dirname,'guided-route-check.json'),JSON.stringify(report,null,2));
 console.log(JSON.stringify({status:report.status,orientation:orientation.length,deep:deep.length,slides:slides.length,pdfs:support.length,failures:[...orientation,...deep,...slides,...pdfs,...support].filter(x=>!x.pass),callouts,requests,errors}));
 await browser.close();if(report.status!=='pass')process.exitCode=1;
})().catch(e=>{console.error(e);process.exit(1)});
