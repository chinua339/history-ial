const {chromium}=require('C:/Users/chinu/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const {pathToFileURL,fileURLToPath}=require('node:url');
const fs=require('node:fs');
const root='C:/Users/chinu/Documents/Codex/History IAL';
(async()=>{
 const browser=await chromium.launch({channel:'msedge',headless:true});
 const page=await browser.newPage({viewport:{width:1360,height:1000}});
 let count=0;const errors=[];page.on('pageerror',e=>errors.push(e.message));
 for(const [name,path] of [['review',root+'/07 Shared Handover/Russia - Full independent check - 2026-11-02.html'],['start',root+'/00 Start Here/History IAL - Start here.html'],['sources',root+'/02 Textbooks and Reading/Unit 2 Russia/Russia source map.html']]){
  await page.goto(pathToFileURL(path).href);
  const hrefs=await page.locator('a[href^="file:"]').evaluateAll(a=>a.map(x=>x.href));
  const bad=hrefs.filter(x=>!fs.existsSync(fileURLToPath(x.split('#')[0])));if(bad.length)throw Error(JSON.stringify(bad));count+=hrefs.length;
  if(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth+2))throw Error('Horizontal overflow '+name);
  await page.screenshot({path:root+'/work/russia-full-check/visual/'+name+'-top.png'});
  if(name==='review'){
   if(await page.locator('section.issue').count()!==29)throw Error('Finding count');
   await page.locator('details').nth(0).evaluate(e=>e.open=true);
   if(await page.locator('details').nth(0).locator('tbody tr').count()!==94)throw Error('Bank count');
   await page.locator('#coverage').scrollIntoViewIfNeeded();
   await page.screenshot({path:root+'/work/russia-full-check/visual/review-coverage.png'});
  }
  if(name==='start'){
   if(await page.locator('#russia li').count()!==15)throw Error('Current file list');
   await page.locator('#russia').scrollIntoViewIfNeeded();await page.screenshot({path:root+'/work/russia-full-check/visual/start-current.png'});
  }
 }
 if(errors.length)throw Error(errors.join('\n'));
 await browser.close();console.log(JSON.stringify({localLinksChecked:count,brokenLinks:0,browserErrors:0,currentPdfLinks:15,bankAuditRows:94,findings:29}));
})().catch(e=>{console.error(e);process.exit(1)});
