// Capture the social card image (docs/og.png): Categories at full view, 1200x630.
// Needs the HTTP server of AGENTS.md "Environment" running on 127.0.0.1:8765.
// Usage: node scripts/capture-og.cjs [output path]
const path=require('node:path');
const {chromium}=require(process.env.STAR_MAP_PLAYWRIGHT||'playwright');
const out=process.argv[2]||path.join(__dirname,'..','docs','og.png');
(async()=>{
 const browser=await chromium.launch({headless:true});
 const page=await browser.newPage({viewport:{width:1200,height:630},deviceScaleFactor:1,reducedMotion:'reduce'});
 const errors=[];page.on('pageerror',e=>errors.push(e.message));
 await page.goto('http://127.0.0.1:8765/');
 await page.waitForFunction(()=>window.starMap?.count>0);
 await page.waitForLoadState('networkidle');await page.waitForTimeout(1500);
 await page.screenshot({path:out});
 await browser.close();
 if(errors.length){console.error(errors.join('\n'));process.exit(1);}
 console.log('wrote '+out);
})().catch(e=>{console.error(e);process.exit(1);});
