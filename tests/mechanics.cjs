const assert=require('node:assert/strict');
const E=require('./expected.cjs');
const {chromium}=require(process.env.STAR_MAP_PLAYWRIGHT||'playwright');
const base='http://127.0.0.1:8765/';
(async()=>{
 const browser=await chromium.launch({headless:true});const page=await browser.newPage({viewport:{width:1440,height:1000}});const errors=[];page.on('pageerror',e=>errors.push(e.message));
 const settle=()=>page.waitForFunction(()=>!window.starMap.transitioning);
 const search=async q=>{await page.keyboard.press('/');await page.locator('#query').fill(q);await page.locator('#results button').first().click();await settle();};
 const clearSearch=async()=>{await page.keyboard.press('/');await page.locator('#query').fill('');await page.keyboard.press('Escape');};
 await page.goto(base);await page.waitForFunction(n=>window.starMap?.count===n,E.entries);
 assert.equal(await page.evaluate(()=>window.starMap.atlasReady),false,'mechanics data must load only on first use');
 // The three views are peers: exactly one is pressed, and pressing it again changes nothing.
 const pressed=()=>page.evaluate(()=>[...document.querySelectorAll('.views button')].filter(b=>b.getAttribute('aria-pressed')==='true').map(b=>b.id));
 assert.deepEqual(await pressed(),['categories']);await page.locator('#categories').click();assert.equal(await page.evaluate(()=>window.starMap.view),'star');assert.equal(await page.evaluate(()=>window.starMap.transitioning),false);
 assert.equal(await page.locator('#categories').textContent(),'Categories');assert.equal(await page.locator('#projection').textContent(),'Timeline');

 // Categories → Mechanics animates the catalog points into the surveyed variants: one-to-one moves, several
 // variants split from one entry, entries outside the survey fade out, works outside the catalog fade in.
 {const crossPage=await browser.newPage({viewport:{width:1440,height:1000}});const crossErrors=[];crossPage.on('pageerror',e=>crossErrors.push(e.message));
  await crossPage.goto(base);await crossPage.waitForFunction(n=>window.starMap?.count===n,E.entries);
  await crossPage.keyboard.press('m');await crossPage.waitForFunction(()=>window.starMap.crossing);
  const vd=JSON.parse(await (await crossPage.request.get(base+'data/atlas/variants.json')).text());
  const compared=Object.values(vd.catalog_coverage).filter(c=>c.status==='compared');
  assert.deepEqual(await crossPage.evaluate(()=>window.starMap.crossSummary),{moves:compared.reduce((n,c)=>n+c.variant_ids.length,0),sources:compared.length,
   fadeOut:E.entries-compared.length,fadeIn:vd.variants.filter(v=>!v.catalog_work_ids.length).length});
  await crossPage.waitForFunction(()=>!window.starMap.transitioning);assert.equal(await crossPage.evaluate(()=>window.starMap.view),'mechanics');
  await crossPage.keyboard.press('c');await crossPage.waitForFunction(()=>window.starMap.crossing);await crossPage.waitForFunction(()=>!window.starMap.transitioning);
  // A view change during the motion settles the old one first.
  await crossPage.keyboard.press('m');await crossPage.waitForFunction(()=>window.starMap.crossing);await crossPage.keyboard.press('t');await crossPage.waitForFunction(()=>window.starMap.view==='timeline'&&!window.starMap.transitioning);
  await crossPage.emulateMedia({reducedMotion:'reduce'});await crossPage.keyboard.press('m');assert.equal(await crossPage.evaluate(()=>window.starMap.crossing),false,'reduced motion switches at once');
  assert.deepEqual(crossErrors,[]);await crossPage.close();}

 // Star → Mechanics keeps the selected entry at the same screen position and shows its variant.
 await search('PAKU PAKU');const workId=await page.evaluate(()=>window.starMap.selectedId);
 const before=await page.evaluate(id=>window.starMap.screenOf(id),workId);
 await page.keyboard.press('m');await page.waitForFunction(()=>window.starMap.view==='mechanics');await settle();
 assert.equal(await page.evaluate(()=>window.starMap.atlasHashChecked),true);
 assert.deepEqual(await pressed(),['mechanics']);await page.keyboard.press('m');assert.equal(await page.evaluate(()=>window.starMap.view),'mechanics','the same key no longer returns to Categories');
 const variantId=await page.evaluate(()=>window.starMap.selectedId);assert.equal(variantId,'web-5f2086b-standard');
 const after=await page.evaluate(id=>window.starMap.screenOf(id),variantId);assert.ok(Math.hypot(after.x-before.x,after.y-before.y)<1,'anchor moved on view change');
 assert.match(await page.locator('#detail-group').textContent(),/MECHANICS/);
 const neighbours=JSON.parse(await (await page.request.get(base+'data/atlas/neighbors.json')).text()).variants[variantId].nearest.map(n=>n.game_id);
 assert.equal(await page.locator('#mech .nearest > li').count(),neighbours.length);assert.equal(neighbours.length,3);
 assert.equal(await page.locator('#mech .nearest details[open]').count(),0,'distances stay folded by default');
 assert.match(await page.locator('#mech').textContent(),/stage1-core-sets-v1/);
 // Compare, then Escape returns to the detail and to the button that opened it.
 await page.locator('#mech .compare').first().click();await page.waitForSelector('#mech .back');assert.match(await page.locator('#mech').textContent(),/Shared/);
 await page.keyboard.press('Escape');assert.equal(await page.locator('#mech .compare').count(),3);assert.equal(await page.evaluate(()=>document.activeElement.className),'compare');
 assert.equal(await page.evaluate(()=>window.starMap.selectedId),variantId);
 // Mechanics → Categories returns the selection to the catalog entry.
 await page.keyboard.press('c');await settle();assert.equal(await page.evaluate(()=>window.starMap.view),'star');assert.equal(await page.evaluate(()=>window.starMap.selectedId),workId);
 await page.keyboard.press('Escape');await clearSearch();

 // A game with several variants: the viewer asks instead of guessing a standard version.
 await search('rRootage');await page.keyboard.press('m');await settle();
 assert.equal(await page.evaluate(()=>window.starMap.selectedId),null);assert.match(await page.locator('#mech').textContent(),/Choose a variant/);
 assert.equal(await page.locator('#mech li .near').count(),4);await page.locator('#mech li .near').nth(1).click();await settle();
 const chosen=await page.evaluate(()=>window.starMap.selectedId);assert.equal(chosen,'windows-1a4e316-psy');
 assert.ok(await page.locator('#mech .variant-row button[aria-current="true"]').count()===1);
 await page.keyboard.press('Escape');await clearSearch();

 // An entry outside the survey: explained, never placed; the camera does not move.
 await settle();const camera=await page.evaluate(()=>({...window.starMap.camera,scale:window.starMap.scale}));
 await page.keyboard.press('/');await page.locator('#query').fill('BulletML');assert.match(await page.locator('#results').textContent(),/not in Mechanics/);await page.locator('#results button').first().click();
 assert.match(await page.locator('#mech').textContent(),/Not mapped in Mechanics.*tool/);assert.deepEqual(await page.evaluate(()=>({...window.starMap.camera,scale:window.starMap.scale})),camera);
 await page.locator('#mech button',{hasText:'Show in Categories'}).click();await page.waitForFunction(()=>window.starMap.view==='star');await settle();
 assert.equal(await page.locator('#detail-title').textContent(),'BulletML');await page.keyboard.press('Escape');await clearSearch();

 // One colour mode for all views: a choice made in one view stays in the others; the legend follows the view.
 await page.keyboard.press('m');await settle();assert.equal(await page.evaluate(()=>window.starMap.colorMode),'image');assert.equal(await page.locator('#legend').isVisible(),false);
 await page.locator('#color-mode').selectOption('input');assert.match(await page.locator('#legend').textContent(),/Input.*Discrete, one kind.*Discrete, several kinds/);
 await page.keyboard.press('c');await settle();assert.equal(await page.evaluate(()=>window.starMap.colorMode),'input');assert.match(await page.locator('#legend').textContent(),/Input.*Not compared/);
 await page.locator('#color-mode').selectOption('year');await page.keyboard.press('m');await settle();assert.equal(await page.evaluate(()=>window.starMap.colorMode),'year');assert.match(await page.locator('#legend').textContent(),/Year/);assert.equal(await page.locator('#legend .ramp').count(),1,'year legend is a continuous ramp');
 await page.locator('#color-mode').selectOption('input');

 // Overlapping points open a candidate list rather than picking the topmost.
 // Closest pairs first; skip one covered by a group name, since the click must reach the map.
 const pairs=await page.evaluate(()=>{const v=window.starMap.variantPositions.filter(p=>p.placed),out=[];for(let i=0;i<v.length;i++)for(let j=i+1;j<v.length;j++)out.push({a:v[i].id,b:v[j].id,d:Math.hypot(v[i].x-v[j].x,v[i].y-v[j].y)});return out.sort((p,q)=>p.d-q.d).slice(0,20);});
 await page.keyboard.press('0');for(let i=0;i<2;i++)await page.keyboard.press('-');
 const box=await page.locator('#map').boundingBox();let spot=null;
 for(const pair of pairs){const sa=await page.evaluate(id=>window.starMap.screenOf(id),pair.a),sb=await page.evaluate(id=>window.starMap.screenOf(id),pair.b);
  // Click midway so both points are equally near (the pair need not coincide exactly).
  const mid={x:(sa.x+sb.x)/2,y:(sa.y+sb.y)/2};if(Math.hypot(sa.x-sb.x,sa.y-sb.y)>=20)continue;
  if(await page.evaluate(([x,y])=>document.elementFromPoint(x,y)?.id==='map',[box.x+mid.x,box.y+mid.y])){spot=mid;break;}}
 assert.ok(spot,'no uncovered overlapping pair');
 assert.ok(spot.x>20&&spot.y>20&&spot.x<box.width-20&&spot.y<box.height-20,'overlap pair off screen');{await page.mouse.click(box.x+spot.x,box.y+spot.y);assert.equal(await page.locator('#pick').isVisible(),true);assert.ok(await page.locator('#pick button').count()>=2);await page.keyboard.press('Escape');assert.equal(await page.locator('#pick').isVisible(),false);}

 // The Axes view is gone: no button, X does nothing, old links open in Mechanics (author 2026-11-05).
 assert.equal(await page.locator('#axes').count(),0);await page.keyboard.press('x');assert.equal(await page.evaluate(()=>window.starMap.view),'mechanics');
 const layouts=JSON.parse(await (await page.request.get(base+'data/atlas/layouts.json')).text());
 await search('PAKU PAKU');assert.match(await page.locator('#mech').textContent(),/Measures/);assert.doesNotMatch(await page.locator('#mech').textContent(),/Same position in Axes/);
 await page.keyboard.press('Escape');await clearSearch();
 // Measure colours: a ramp legend with end labels; catalog entries take their variants' value or "variants differ".
 await page.locator('#color-mode').selectOption('automation');assert.match(await page.locator('#legend').textContent(),/Automation.*all by input.*all automatic.*unknown/);assert.equal(await page.locator('#legend .ramp').count(),1);
 await page.locator('#color-mode').selectOption('isolation');assert.match(await page.locator('#legend').textContent(),/Isolation.*close.*isolated.*Not novelty/);
 await page.keyboard.press('c');await settle();assert.match(await page.locator('#legend').textContent(),/Isolation.*variants differ.*not compared/);
 await page.keyboard.press('m');await settle();await page.locator('#color-mode').selectOption('input');
 // Zoomed in, a screenshot tile keeps the colour mode as a square frame; Image mode has none.
 const edgePixel=()=>page.evaluate(()=>{const id=window.starMap.selectedId,c=window.starMap.screenOf(id),s=29*window.starMap.scale,d=devicePixelRatio;
  return [...document.querySelector('#map').getContext('2d').getImageData(Math.floor((c.x-s/2)*d)-1,Math.round(c.y*d),3,1).data].filter((_,i)=>i%4<3);});
 await search('PAKU PAKU');assert.ok(await page.evaluate(()=>window.starMap.scale)>=1.85);await page.waitForTimeout(100);
 const inputEdge=await edgePixel();await page.locator('#color-mode').selectOption('year');await page.waitForTimeout(100);const yearEdge=await edgePixel();
 await page.locator('#color-mode').selectOption('image');await page.waitForTimeout(100);const imageEdge=await edgePixel();
 assert.notDeepEqual(inputEdge,yearEdge,'the frame follows the colour mode');assert.notDeepEqual(inputEdge,imageEdge,'no frame in Image mode');
 await page.keyboard.press('Escape');await clearSearch();await page.locator('#color-mode').selectOption('input');
 // The Find panel is the list (List view merged 2026-11-05). In Mechanics it sorts by a measure, highest first,
 // showing each value; Default keeps the original order. It follows the view and returns after a detail closes.
 await page.keyboard.press('/');await page.locator('#query').fill('');assert.equal(await page.locator('#sort-pick').isVisible(),true);
 const rowCount=await page.locator('#results button').count();assert.ok(rowCount>=E.variants,'every variant (and entries outside the survey) is listed');
 const defaultFirst=await page.locator('#results button span').first().textContent();
 await page.locator('#list-sort').selectOption('role_swaps');assert.match(await page.locator('#results-count').textContent(),/by Role swaps, highest first/);
 const swaps=Object.values(layouts.variants).map(v=>v.axes.role_swaps.value);assert.match(await page.locator('#results button').first().textContent(),new RegExp('Role swaps: '+Math.max(...swaps)));
 const measureTexts=await page.locator('#results small.measure').allTextContents();const nums=measureTexts.map(t=>+t.split(': ')[1]);assert.equal(nums.length,E.variants);assert.deepEqual(nums,[...nums].sort((a,b)=>b-a),'sorted highest first');
 assert.equal(nums.filter(n=>n>0).length,swaps.filter(n=>n>0).length);
 // Discrete input is split by Signal variety: the most varied discrete game reads "several kinds" in the status.
 await page.locator('#list-sort').selectOption('signal_variety');await page.locator('#results button').first().focus();assert.match(await page.locator('#count').textContent(),/Input: (Discrete, several kinds|Mixed)/);
 await page.locator('#results button').first().press('Enter');await settle();assert.ok(await page.evaluate(()=>window.starMap.selectedId));assert.equal(await page.locator('#search-panel').isVisible(),false);
 await page.keyboard.press('Escape');assert.equal(await page.locator('#search-panel').isVisible(),true,'back to the list');
 assert.equal(await page.evaluate(()=>document.activeElement===document.querySelector('#results button')),true,'focus returns to the chosen row');
 await page.locator('#list-sort').selectOption('default');assert.equal(await page.locator('#results button span').first().textContent(),defaultFirst);assert.equal(await page.locator('#results small.measure').count(),0);
 // The list follows the view: Categories lists the catalog, without the sort.
 await page.locator('#categories').click();await settle();assert.equal(await page.locator('#search-panel').isVisible(),true);assert.equal(await page.locator('#results button').count(),E.entries);assert.equal(await page.locator('#sort-pick').isVisible(),false);
 await page.locator('#mechanics').click();await settle();await page.keyboard.press('Escape');assert.equal(await page.locator('#search-panel').isVisible(),false);

 // Deep link to a variant.
 await page.goto('about:blank');await page.goto(base+'#view=mechanics&variant=windows-1a4e316-gw');await page.waitForFunction(()=>window.starMap?.selectedId==='windows-1a4e316-gw');assert.equal(await page.evaluate(()=>window.starMap.view),'mechanics');

 // Mobile: every header control stays on screen; the detail opens below the map.
 for(const [w,h]of [[390,844],[320,568]]){await page.setViewportSize({width:w,height:h});await page.waitForTimeout(200);
  for(const id of ['search-open','categories','projection','mechanics','about-open']){const b=await page.locator('#'+id).boundingBox();assert.ok(b.x>=0&&b.x+b.width<=w,`${id} off screen at ${w}px`);}
  assert.equal(await page.locator('#detail').isVisible(),true);}
 await page.setViewportSize({width:1440,height:1000});

 // Groups (trial 3 decisions): coarse names at the overview, finer when zoomed, only stable groups named.
 const groups=await browser.newPage({viewport:{width:1440,height:1000}});const groupErrors=[];groups.on('pageerror',e=>groupErrors.push(e.message));
 const gsettle=()=>groups.waitForFunction(()=>!window.starMap.transitioning);
 await groups.goto(base);await groups.waitForFunction(n=>window.starMap?.count===n,E.entries);
 // Group is no longer a colour (author 2026-11-05); a measure colour chosen in Categories loads the Mechanics data on demand.
 assert.equal(await groups.locator('#color-mode option[value="group"]').count(),0);assert.equal(await groups.locator('#color-mode option[value="none"]').count(),0);
 assert.deepEqual(await groups.locator('#color-mode option').evaluateAll(o=>o.map(x=>x.value)),['image','year','platform','input','automation','isolation']);
 await groups.locator('#color-mode').selectOption('automation');await groups.waitForFunction(()=>window.starMap.atlasReady&&window.starMap.colorMode==='automation');
 assert.match(await groups.locator('#legend').textContent(),/Automation.*variants differ.*not compared/);assert.match(await groups.locator('#count').textContent(),new RegExp(`${E.entries} entries`),'status returns after loading');await groups.locator('#color-mode').selectOption('year');
 await groups.keyboard.press('m');await groups.waitForFunction(()=>window.starMap.view==='mechanics');await gsettle();await groups.waitForTimeout(100);
 const clusterDoc=JSON.parse(await (await groups.request.get(base+'data/atlas/clusters.json')).text());
 const stable=new Set(clusterDoc.levels.flatMap(l=>l.clusters.filter(c=>c.stability.stable).map(c=>c.id)));
 const coarse=clusterDoc.levels[clusterDoc.levels.length-1].id;
 assert.equal(await groups.evaluate(()=>window.starMap.groupLevel),coarse);
 const shown=await groups.evaluate(()=>window.starMap.groupLabels);assert.ok(shown.length>0&&shown.every(id=>stable.has(id)&&id.startsWith(coarse)),'only stable groups of the shown level are named');
 for(let i=0;i<4;i++)await groups.keyboard.press('=');await groups.waitForTimeout(100);
 assert.notEqual(await groups.evaluate(()=>window.starMap.groupLevel),coarse,'zooming in shows a finer level');
 await groups.keyboard.press('0');await groups.waitForTimeout(100);
 // A group card explains the group and dims non-members; Escape closes it.
 const overview=await groups.evaluate(()=>window.starMap.scale);await groups.locator('.glabel:visible').first().click();await groups.waitForFunction(()=>window.starMap.focusGroupId);await gsettle();
 // Opening a group moves the camera so every member is visible beside the detail panel; its level stays drawn.
 const focusId=await groups.evaluate(()=>window.starMap.focusGroupId),focus=clusterDoc.levels.flatMap(l=>l.clusters).find(c=>c.id===focusId);
 const panelLeft=(await groups.locator('#detail').boundingBox()).x,mapBox=await groups.locator('#map').boundingBox();
 for(const id of focus.members){const p=await groups.evaluate(id=>window.starMap.screenOf(id),id);assert.ok(p.x>=0&&p.x+mapBox.x<=panelLeft&&p.y>=0&&p.y<=mapBox.height,`member ${id} hidden after opening its group`);}
 assert.equal(await groups.evaluate(()=>window.starMap.groupLevel),focusId.split('-')[0]);
 assert.ok(await groups.evaluate(()=>window.starMap.scale)>overview*1.15,'opening a group from the overview zooms in');
 assert.match(await groups.locator('#mech').textContent(),/Why it holds together.*Distinctive/s);assert.match(await groups.locator('#mech').textContent(),/not a genre/);
 assert.equal(await groups.locator('#out').isVisible(),false,'no member link on a group card');assert.match(await groups.locator('#detail-date').textContent(),/representative/);
 await groups.keyboard.press('Escape');assert.equal(await groups.evaluate(()=>window.starMap.focusGroupId),null);
 // A shaded area away from any point: hover names the group, a press opens it (points keep priority).
 await gsettle();const mapAt=await groups.locator('#map').boundingBox();
 const area=await groups.evaluate(({w,h})=>{const map=document.querySelector('#map'),r=map.getBoundingClientRect();for(let y=40;y<h-120;y+=5)for(let x=40;x<w-40;x+=5){const g=window.starMap.groupAt(x,y);if(g&&!window.starMap.hitAt(x,y)&&document.elementFromPoint(r.x+x,r.y+y)===map)return {x,y,g};}return null;},{w:mapAt.width,h:mapAt.height});
 assert.ok(area,'some shaded area is pressable at the overview');
 const pressable=await groups.evaluate(({w,h})=>{const ids=new Set();for(let y=40;y<h-120;y+=9)for(let x=40;x<w-40;x+=9){const g=window.starMap.groupAt(x,y);if(g)ids.add(g);}return [...ids];},{w:mapAt.width,h:mapAt.height});
 assert.ok(pressable.every(id=>stable.has(id)),'unstable groups are neither drawn nor selectable');
 await groups.mouse.move(mapAt.x+area.x,mapAt.y+area.y);await groups.waitForFunction(id=>window.starMap.hoverGroupId===id,area.g);
 assert.match(await groups.locator('#count').textContent(),/^Group: .*click to open/);
 await groups.mouse.click(mapAt.x+area.x,mapAt.y+area.y);await groups.waitForFunction(id=>window.starMap.focusGroupId===id,area.g);
 await groups.keyboard.press('Escape');await gsettle();
 // Similarity bars and highlight of a shared rule skeleton, counted from features.json.
 await groups.keyboard.press('/');await groups.locator('#query').fill('PAKU PAKU');await groups.locator('#results button').first().click();await gsettle();
 assert.equal(await groups.locator('#mech .simbar').count(),3);
 const token=await groups.locator('#mech .nearest .token').first().getAttribute('data-token');
 const feats=JSON.parse(await (await groups.request.get(base+'data/atlas/features.json')).text()).variants;
 const holders=Object.values(feats).filter(f=>Object.values(f.categories).some(c=>token in c)).length;
 await groups.locator('#mech .nearest .token').first().focus();await groups.waitForFunction(()=>window.starMap.highlightCount!==null);
 assert.equal(await groups.evaluate(()=>window.starMap.highlightCount),holders);assert.match(await groups.locator('#count').textContent(),new RegExp(`${holders} of ${E.variants}`));
 await groups.locator('#close').focus();await groups.waitForFunction(()=>window.starMap.highlightCount===null);
 // PAKU PAKU's shown groups follow clusters.json (only stable groups are shown, smallest first).
 {const cl=JSON.parse(await (await groups.request.get(base+'data/atlas/clusters.json')).text());const sizes=cl.levels.flatMap(l=>l.clusters).filter(c=>c.stability.stable&&c.members.includes('web-5f2086b-standard')).map(c=>c.size_games).sort((x,y)=>x-y);assert.match(await groups.locator('#mech').textContent(),sizes.length?new RegExp('Groups.*'+sizes.join(' games.*')+' games','s'):/GroupsNot in a group/);}
 assert.doesNotMatch(await groups.locator('#mech').textContent(),/Fine|Middle|Coarse|in no group/,'no level names in the detail');
 // A single-variant game in no shown (stable) group, chosen from clusters.json so the check follows the data.
 const loner=await (async()=>{const cl=JSON.parse(await (await groups.request.get(base+'data/atlas/clusters.json')).text());const vs=JSON.parse(await (await groups.request.get(base+'data/atlas/variants.json')).text()).variants;const per={};vs.forEach(v=>{per[v.game_id]=(per[v.game_id]||0)+1;});const inStable=new Set(cl.levels.flatMap(l=>l.clusters).filter(c=>c.stability.stable).flatMap(c=>c.members));const titles={};vs.forEach(v=>{titles[v.title]=(titles[v.title]||0)+1;});const pick=vs.filter(v=>per[v.game_id]===1&&titles[v.title]===1&&v.comparable&&!inStable.has(v.variant_id)).sort((a,b)=>a.title.localeCompare(b.title))[0];assert.ok(pick,'some game is in no shown group');return pick.title;})();
 await groups.keyboard.press('/');await groups.locator('#query').fill(loner);await groups.locator('#results button').first().click();await gsettle();
 assert.match(await groups.locator('#mech').textContent(),/GroupsNot in a group/,loner+': a game outside every shown group says so once');
 // A single-variant game with exactly two shown (stable) groups, the larger the direct parent of the smaller, chosen from clusters.json so the check
 // follows the data: both groups listed smallest first, and the smaller group's card names the larger one.
 const nested=await (async()=>{const cl=JSON.parse(await (await groups.request.get(base+'data/atlas/clusters.json')).text());const vs=JSON.parse(await (await groups.request.get(base+'data/atlas/variants.json')).text()).variants;const per={};vs.forEach(v=>{per[v.game_id]=(per[v.game_id]||0)+1;});const stable=cl.levels.flatMap(l=>l.clusters).filter(c=>c.stability.stable);const titles={};vs.forEach(v=>{titles[v.title]=(titles[v.title]||0)+1;});const pick=vs.filter(v=>per[v.game_id]===1&&titles[v.title]===1&&v.comparable).map(v=>{const gs=stable.filter(c=>c.members.includes(v.variant_id)).sort((a,b)=>a.size_games-b.size_games);return {v,gs,sizes:gs.map(c=>c.size_games)};}).filter(x=>x.gs.length===2&&x.sizes[0]<x.sizes[1]&&x.gs[0].parent===x.gs[1].id).sort((a,b)=>a.v.title.localeCompare(b.v.title))[0];assert.ok(pick,'some game has two nested shown groups');return {title:pick.v.title,sizes:pick.sizes};})();
 await groups.keyboard.press('/');await groups.locator('#query').fill(nested.title);await groups.locator('#results button').first().click();await gsettle();
 assert.equal(await groups.locator('#mech .groups button').count(),2,nested.title+': two nested groups, smallest first');
 assert.match(await groups.locator('#mech .groups').textContent(),new RegExp(nested.sizes[0]+' games.*'+nested.sizes[1]+' games','s'));
 await groups.locator('#mech .groups button').first().click();await groups.waitForFunction(()=>window.starMap.focusGroupId);
 assert.equal(await groups.locator('#detail-group').textContent(),'MECHANICS · GROUP');assert.match(await groups.locator('#mech').textContent(),new RegExp('Larger and smaller groups.*Larger · '+nested.sizes[1]+' games','s'));
 await groups.keyboard.press('Escape');
 // A link made while the Axes view existed opens in Mechanics.
 await groups.goto('about:blank');await groups.goto(base+'#view=axes&variant=web-5f2086b-standard');await groups.waitForFunction(()=>window.starMap?.selectedId==='web-5f2086b-standard');assert.equal(await groups.evaluate(()=>window.starMap.view),'mechanics');
 assert.equal(await groups.evaluate(async()=>(await import('./mechanics.js')).tokenText('interaction=player|score|state:score')),'The player scores');
 assert.equal(await groups.evaluate(async()=>(await import('./mechanics.js')).tokenText('interaction=player|modify_state|state:time')),'The player changes a timer');
 assert.equal(await groups.evaluate(async()=>(await import('./mechanics.js')).tokenText('interaction=player|destroy|collectible')),'The player picks up a collectible');
 assert.equal(await groups.evaluate(async()=>(await import('./mechanics.js')).tokenText('score_trigger=timeout')),'Scores when a timer fires (timeout)');assert.equal(await groups.evaluate(async()=>(await import('./mechanics.js')).tokenText('score_trigger=periodic')),'Scores over time or distance (periodic)');assert.equal(await groups.evaluate(async()=>(await import('./mechanics.js')).tokenText('difficulty=decrease|state:distance')),'Distances to the next event get shorter over play');assert.equal(await groups.evaluate(async()=>(await import('./mechanics.js')).tokenText('absent:action=move')),'Has no move action');
 // A skeleton that exists only as another role of the player's own entity is marked "(the player)" in the detail
 // (rule structure; since tokens-0.6 such tokens are rare among the first similarity reasons).
 const vdoc=JSON.parse(await (await groups.request.get(base+'data/atlas/variants.json')).text()).variants;
 const marked=vdoc.find(v=>v.player_entity_tokens.length);
 await groups.goto('about:blank');await groups.goto(base+'#view=mechanics&variant='+marked.variant_id);await groups.waitForFunction(id=>window.starMap?.selectedId===id,marked.variant_id);
 await groups.locator('#mech details.structure summary').click();await groups.waitForFunction(()=>document.querySelector('#mech details.structure .cat'));
 assert.match(await groups.locator('#mech details.structure').textContent(),/\(the player\)/);
 // Every measure has one short line beside its value in the detail.
 assert.equal(await groups.locator('#mech .axes-values .axis-note').count(),5);
 assert.equal(await groups.evaluate(async()=>(await import('./mechanics.js')).tokenText('interaction=player|destroy|resource')),'The player removes a resource (mostly pickups)');
 assert.equal(await groups.evaluate(async()=>(await import('./mechanics.js')).tokenText('interaction=none|destroy|player')),'The player is removed by a rule (falling out, being boxed in, …)');
 assert.equal(await groups.evaluate(async()=>(await import('./mechanics.js')).tokenText('difficulty=decrease|state:time')),'Waits and durations get shorter over play');
 for(const [t,text] of [['interaction=none|score|state:score','Score is added by a rule (over time, on clearing, …)'],['interaction=none|destroy|hazard','A hazard is removed by a rule (off screen, timed out, …)'],['interaction=none|-|terrain','A rule involves a terrain (no direct effect)'],['interaction=none|-|none','A rule with no direct effect'],['interaction=none|spawn|hazard','The game spawns a hazard']])
  assert.equal(await groups.evaluate(async t=>(await import('./mechanics.js')).tokenText(t),t),text);
 for(const [t,text] of [['interaction=none|move|state:position','Things move on their own (enemies, walls, balls, …)'],['interaction=player|move|state:position','The player moves things']])
  assert.equal(await groups.evaluate(async t=>(await import('./mechanics.js')).tokenText(t),t),text);
 for(const [t,text] of [['transition=-{target}+{}','Can no longer be hit or scored (target spent)'],['transition=-{hazard+target}+{}','Stops being a hazard/target']])
  assert.equal(await groups.evaluate(async t=>(await import('./mechanics.js')).tokenText(t),t),text);
 for(const [t,text] of [['conversion={collectible}|consumed=true>state:score','A collectible is used up for score'],['conversion={player}|consumed=false>state:score','The player earns score and stays'],['conversion=state:inventory|consumed=null>state:score','Inventory turns into score']])
  assert.equal(await groups.evaluate(async t=>(await import('./mechanics.js')).tokenText(t),t),text);
 // A surveyed work outside the catalog: says so (not "could not load") and links the source the survey read.
 await groups.goto('about:blank');await groups.goto(base+'#view=mechanics&variant=web-54a31642-standard');await groups.waitForFunction(()=>window.starMap?.selectedId==='web-54a31642-standard');
 assert.equal(await groups.locator('#catalog-note').isVisible(),true);assert.equal(await groups.locator('#image-note').isVisible(),false);assert.equal(await groups.locator('#link-note').isVisible(),false);
 assert.equal(await groups.locator('#out').textContent(),'Source ↗');assert.equal(await groups.locator('#out').getAttribute('href'),'https://github.com/abagames/chat-craft-click');
 await groups.keyboard.press('/');await groups.locator('#query').fill('PAKU PAKU');await groups.locator('#results button').first().click();
 assert.equal(await groups.locator('#catalog-note').isVisible(),false);assert.notEqual(await groups.locator('#out').textContent(),'Source ↗');
 // Deep link to a group card.
 const stableId=clusterDoc.levels[1].clusters.find(c=>c.stability.stable).id;
 await groups.goto('about:blank');await groups.goto(base+'#view=mechanics&group='+stableId);await groups.waitForFunction(id=>window.starMap?.focusGroupId===id,stableId);
 const unstableId=clusterDoc.levels.flatMap(l=>l.clusters).find(c=>!c.stability.stable).id;
 await groups.goto('about:blank');await groups.goto(base+'#view=mechanics&group='+unstableId);await groups.waitForFunction(()=>window.starMap?.view==='mechanics');await groups.waitForTimeout(300);
 assert.equal(await groups.evaluate(()=>window.starMap.focusGroupId),null,'no card for an unstable group');
 assert.deepEqual(groupErrors,[]);await groups.close();

 // A generated file that does not match its manifest is refused; Star and Timeline keep working.
 const tampered=await browser.newPage({viewport:{width:1440,height:1000}});const tamperedErrors=[];tampered.on('pageerror',e=>tamperedErrors.push(e.message));
 await tampered.route('**/data/atlas/manifest.json',async r=>{const res=await r.fetch();const m=await res.json();m.outputs_sha256['layouts.json']='0'.repeat(64);await r.fulfill({response:res,json:m});});
 await tampered.goto(base);await tampered.bringToFront();await tampered.waitForFunction(n=>window.starMap?.count===n,E.entries);await tampered.locator('#mechanics').click();
 await tampered.waitForFunction(()=>document.querySelector('#count').textContent.includes('Mechanics unavailable'));assert.equal(await tampered.evaluate(()=>window.starMap.view),'star');
 await tampered.locator('#projection').click();await tampered.waitForFunction(()=>window.starMap.sideMode);assert.deepEqual(tamperedErrors,[]);

 assert.deepEqual(errors,[]);await page.screenshot({path:'tests/mechanics.png'});await browser.close();
 console.log('PASS: lazy checked data, anchored view change, nearest/compare, variant choice, unmapped entry, one colour mode for all views, cross-family transition (moves/splits/fades, interruption, reduced motion), overlap list, no Axes view (old links → Mechanics), Discrete split, measure colours, colour frame on screenshots, Find panel as the list (sort by measure, follows the view, return after detail), deep link, mobile header, peer view buttons, groups (levels, stable names, card, area hover/press, deep link), similarity bars, rule highlight, player-role note, works outside the catalog, measure colour loads the data from Categories, hash mismatch');
})().catch(e=>{console.error(e);process.exit(1)});
