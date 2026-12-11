// "No close games" (author 2026-11-05): a variant whose nearest games are all at or beyond close_limit lists none
// and draws no neighbour lines; a variant with close neighbours lists only those.
const assert=require('node:assert/strict');const {chromium}=require(process.env.STAR_MAP_PLAYWRIGHT||'playwright');
(async()=>{const browser=await chromium.launch({headless:true}),page=await browser.newPage({viewport:{width:1440,height:1000}}),errors=[];
 page.on('pageerror',e=>errors.push(e.message));await page.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());
 const base='http://127.0.0.1:8765/';
 const nb=JSON.parse(await (await page.request.get(base+'data/atlas/neighbors.json')).text());
 const entries=Object.entries(nb.variants),none=entries.find(([,n])=>n.nearest.length===3&&n.nearest.every(e=>!e.close)),some=entries.find(([,n])=>n.nearest.some(e=>e.close)&&n.nearest.some(e=>!e.close));
 assert.ok(none&&some,'data has both cases');
 await page.goto(base+'#view=mechanics&variant='+encodeURIComponent(none[0]));await page.waitForSelector('#mech:not([hidden])');
 assert.match(await page.locator('#mech').textContent(),/No close games/);assert.equal(await page.locator('#mech ol.nearest > li').count(),0);
 assert.doesNotMatch(await page.locator('#mech').textContent(),/Fewer than 3 comparable games/);
 await page.goto(base+'#view=mechanics&variant='+encodeURIComponent(some[0]));await page.reload();await page.waitForSelector('#mech ol.nearest > li');
 assert.equal(await page.locator('#mech ol.nearest > li').count(),some[1].nearest.filter(e=>e.close).length);assert.doesNotMatch(await page.locator('#mech').textContent(),/No close games/);
 assert.deepEqual(errors,[]);await browser.close();console.log('PASS: close neighbours only, "No close games" when none');})().catch(e=>{console.error(e);process.exit(1);});
