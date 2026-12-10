const fs=require('node:fs'),path=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require('C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1209-891-0_26.1209.891.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/playwright');
(async()=>{
 const browser=await chromium.launch({executablePath:'C:/Program Files/Google/Chrome/Application/chrome.exe',headless:true});
 const context=await browser.newContext({offline:true,javaScriptEnabled:false,viewport:{width:1280,height:900},reducedMotion:'reduce'});
 const page=await context.newPage();const requests=[],errors=[];
 page.on('request',r=>{if(/^https?:/.test(r.url()))requests.push(r.url())});page.on('pageerror',e=>errors.push(e.message));
 await page.goto(pathToFileURL(path.join(__dirname,'../index.html')).href);
 await page.screenshot({path:path.join(__dirname,'html-desktop.png')});
 let info=await page.evaluate(()=>({lang:document.documentElement.lang,title:document.title,images:[...document.images].map(i=>({alt:i.alt,loaded:i.complete&&i.naturalWidth>0})),math:document.querySelectorAll('.katex').length,mathErrors:document.querySelectorAll('.katex-error').length,missingAnchors:[...document.querySelectorAll('a[href^="#"]')].filter(a=>!document.getElementById(a.hash.slice(1))).map(a=>a.hash),summaryCount:document.querySelectorAll('summary').length}));
 const question=page.locator('main details').first();
 await question.locator('summary').click();await page.waitForTimeout(100);
 let mouseOpened=await question.evaluate(e=>e.open);
 await question.locator('summary').focus();await page.keyboard.press('Enter');await page.waitForTimeout(100);
 let keyboardClosed=await question.evaluate(e=>!e.open);
 await question.locator('summary').focus();await page.keyboard.press('Space');await page.waitForTimeout(100);
 let keyboardOpened=await question.evaluate(e=>e.open);
 // Open every native disclosure with actual pointer activation (works with scripts disabled).
 const details=page.locator('details');for(let i=0;i<await details.count();i++){if(!await details.nth(i).evaluate(e=>e.open))await details.nth(i).locator('summary').click();}
 let sizes=[];
 for(const width of [320,360,390,1280]){
  await page.setViewportSize({width,height:900});
  let result=await page.evaluate(()=>({viewport:innerWidth,scrollWidth:document.documentElement.scrollWidth,overflowElements:[...document.body.querySelectorAll('*')].filter(e=>{let r=e.getBoundingClientRect();return r.right>innerWidth+1&&!e.closest('.table-wrap,.equation,pre,math')&&getComputedStyle(e).position!=='absolute'}).slice(0,12).map(e=>({tag:e.tagName,cls:e.className,width:e.getBoundingClientRect().width})),equations:document.querySelectorAll('.equation').length,detailsClosed:[...document.querySelectorAll('details')].filter(e=>!e.open).length}));
  sizes.push(result);
  if(width===390){await page.goto(pathToFileURL(path.join(__dirname,'../index.html')).href+'#muc-9');await page.screenshot({path:path.join(__dirname,'html-mobile-math.png')});}
 }
 await page.setViewportSize({width:1280,height:900});
 await page.goto(pathToFileURL(path.join(__dirname,'../index.html')).href+'#lo-trinh-slide');await page.screenshot({path:path.join(__dirname,'html-slide-route.png')});
 const report={...info,sizes,mouseOpened,keyboardClosed,keyboardOpened,networkRequests:requests,pageErrors:errors,offline:true,javaScriptEnabled:false,browser:'Chrome headless, Playwright',status:info.mathErrors===0&&info.missingAnchors.length===0&&info.images.every(i=>i.loaded)&&sizes.every(s=>s.scrollWidth===s.viewport)&&mouseOpened&&keyboardClosed&&keyboardOpened?'pass':'fail'};
 fs.writeFileSync(path.join(__dirname,'html-check.json'),JSON.stringify(report,null,2));
 console.log(JSON.stringify(report));await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
