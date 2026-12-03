const {chromium}=require('C:/Users/chinu/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
(async()=>{const browser=await chromium.launch({channel:'msedge',headless:true});const page=await browser.newPage({viewport:{width:1250,height:950}});const errors=[];page.on('pageerror',e=>errors.push(e.message));
const root=path.resolve(__dirname,'../..');
const files=[['report',path.join(root,'07 Shared Handover','Britain and Russia - Independent completion review - 2026-11-02.html')],['start',path.join(root,'00 Start Here','History IAL - Start here.html')]];
for(const [name,file] of files){await page.goto(pathToFileURL(file).href);await page.screenshot({path:path.join(__dirname,'visual',name+'-top.png')}); if(name==='report'){await page.locator('#coverage').scrollIntoViewIfNeeded();await page.screenshot({path:path.join(__dirname,'visual',name+'-coverage.png')});} console.log(name,await page.title(),await page.evaluate(()=>({width:document.documentElement.clientWidth,scrollWidth:document.documentElement.scrollWidth})))}
console.log('browserErrors',JSON.stringify(errors));await browser.close();})();
