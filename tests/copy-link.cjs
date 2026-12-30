const assert=require('node:assert/strict');
const {chromium}=require(process.env.STAR_MAP_PLAYWRIGHT||'playwright');
const base='http://127.0.0.1:8765/';
(async()=>{
 const browser=await chromium.launch({headless:true}),errors=[];
 const open=async(options={})=>{const context=await browser.newContext({viewport:{width:1440,height:1000},reducedMotion:'reduce',...options}),page=await context.newPage();page.on('pageerror',e=>errors.push(e.message));await page.route('**/*',r=>new URL(r.request().url()).hostname==='127.0.0.1'?r.continue():r.abort());return page;};
 const idle=page=>page.waitForFunction(()=>window.starMap&&!window.starMap.transitioning);
 const page=await open({permissions:['clipboard-read','clipboard-write']}),other=await open();
 const copy=async()=>{await page.locator('#copy-link').click();await page.waitForFunction(()=>document.querySelector('#copy-label').textContent==='Copied');return page.evaluate(()=>navigator.clipboard.readText());};
 const load=async url=>{await other.goto('about:blank');await other.goto(url);await idle(other);};
 const params=url=>Object.fromEntries(new URLSearchParams(new URL(url).hash.slice(1)));
 const state=p=>p.evaluate(()=>{const s=window.starMap,box=document.querySelector('#map').getBoundingClientRect();return {view:s.view,color:s.colorMode,scale:s.scale,x:(box.width/2-s.camera.x)/s.scale,y:(box.height/2-s.camera.y)/s.scale,selected:s.selectedId,group:s.focusGroupId,q:document.querySelector('#query').value,play:document.querySelector('#play-only').checked};});
 const same=(a,b)=>{for(const k of ['view','color','selected','group','q','play'])assert.equal(b[k],a[k],k);assert.ok(Math.abs(b.scale/a.scale-1)<1e-3,'scale');assert.ok(Math.hypot(a.x-b.x,a.y-b.y)*a.scale<1.5,'center');};
 await page.goto(base);await idle(page);

 // The initial state needs only the view; every view opens at "All" from its own link.
 let url=await copy();assert.deepEqual(params(url),{view:'star'});assert.equal(await page.locator('#copy-status').textContent(),'Link copied');
 await page.waitForFunction(()=>document.querySelector('#copy-label').textContent==='Copy link');
 for(const [key,view]of [['t','timeline'],['m','mechanics']]){await page.keyboard.press(key);await page.waitForFunction(v=>window.starMap.view===v,view);await idle(page);await page.keyboard.press('0');url=await copy();assert.deepEqual(params(url),{view});await load(url);same(await state(page),await state(other));}

 // Position, color and filters come back together.
 await page.keyboard.press('t');await idle(page);await page.locator('#color-mode').selectOption('automation');await page.waitForFunction(()=>window.starMap.colorMode==='automation');
 await page.locator('#search-open').click();await page.locator('#query').fill('a & b');await page.locator('#play-only').check();await page.keyboard.press('Escape');
 await page.keyboard.press('0');for(const k of ['=','=','ArrowRight','ArrowDown'])await page.keyboard.press(k);
 url=await copy();assert.deepEqual(Object.keys(params(url)).sort(),['at','color','play','q','view']);await load(url);same(await state(page),await state(other));assert.equal(await other.locator('#color-mode').inputValue(),'automation');

 // An open detail is linked by ID, without a position, in the view it was opened in.
 await page.locator('#search-open').click();await page.locator('#play-only').uncheck();await page.locator('#query').fill('PAKU PAKU');await page.locator('#results button').first().click();const work=await page.evaluate(()=>window.starMap.selectedId);
 url=await copy();assert.equal(params(url).work,work);assert.equal(params(url).view,'timeline');assert.equal('at'in params(url),false);await load(url);assert.equal((await state(other)).view,'timeline');assert.equal((await state(other)).selected,work);
 await page.keyboard.press('m');await page.waitForFunction(()=>window.starMap.view==='mechanics');const shown=await state(page);url=await copy();assert.ok(params(url).variant||params(url).work);await load(url);assert.equal((await state(other)).selected,shown.selected);
 await page.locator('#close').click();await page.keyboard.press('Escape');

 // A link pasted into an open tab is applied; broken values fall back.
 await other.goto(base+'#view=timeline&color=year');await other.waitForFunction(()=>window.starMap.view==='timeline'&&window.starMap.colorMode==='year');assert.equal((await state(other)).selected,null);assert.equal(await other.locator('#detail').isVisible(),false);
 await other.goto(base+'#work='+work);await other.waitForFunction(id=>window.starMap.view==='star'&&window.starMap.selectedId===id,work);assert.equal((await state(other)).color,'image');
 await other.goto(base+'#view=timeline&at=0,0,1');assert.equal(new URL(other.url()).hash,'#view=timeline&at=0,0,1','the pasted link stays in the address bar');await idle(other);
 await load(base+'#view=toString&color=nope&at=1,x,-3');const plain=await state(other);await load(base);same(await state(other),plain);

 // The key does not fire while typing. Without a clipboard the link is offered for copying by hand.
 await other.evaluate(()=>Object.defineProperty(navigator,'clipboard',{value:undefined}));
 await other.keyboard.press('/');await other.keyboard.type('l');assert.equal(await other.locator('#link-box').isVisible(),false);await other.locator('#query').fill('');await other.keyboard.press('Escape');
 await other.keyboard.press('l');assert.equal(await other.locator('#link-url').inputValue(),base+'#view=star');assert.equal(await other.evaluate(()=>getSelection().toString()||document.activeElement.value.slice(document.activeElement.selectionStart,document.activeElement.selectionEnd)),base+'#view=star');
 await other.keyboard.press('Escape');assert.equal(await other.locator('#link-box').isVisible(),false);

 // The button stays inside the screen and reachable with a detail open.
 for(const [width,height]of [[1440,1000],[390,844],[320,568]]){await page.setViewportSize({width,height});const box=await page.locator('#copy-link').boundingBox();assert.ok(box.x>=0&&box.x+box.width<=width&&box.y+box.height<=height,`button at ${width}`);if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/${width}.png`});}
 await page.keyboard.press('/');await page.locator('#query').fill('PAKU PAKU');await page.locator('#results button').first().click();await copy();if(process.env.SHOTS)await page.screenshot({path:`${process.env.SHOTS}/detail.png`});
 assert.deepEqual(errors,[]);await browser.close();console.log('PASS: copied links restore view, position, color, filters and details; pasted and broken links, fallback field, narrow footer');
})().catch(e=>{console.error(e);process.exit(1)});
