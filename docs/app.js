import {cloud,centers,sideLayout,spreadLabels} from './layout.js';
import {loadAtlas,CATEGORIES,CATEGORY_NAMES,tokenText,formatAxisValue,yearColor,rampColor,INPUT_COLORS,platformColors,variantPlatform,VARIANT_PLATFORMS,NEUTRAL,AXIS_NOTES,groupColor,groupName,similarityParts} from './mechanics.js';
const $=id=>document.getElementById(id);
const names={one_button:'ONE BUTTON',flash:'FLASH',browser:'BROWSER',windows:'WINDOWS',palm:'PALM',misc:'MISC',java:'JAVA',piece:'P/ECE',i_appli:'iAPPLI',wonder_witch:'WONDERWITCH',petitcom:'PETITCOM',pc_98:'PC-98',unity:'UNITY',pocket_cosmo:'POCKET COSMO',ruputer:'RUPUTER',zaurus:'ZAURUS',pc_60:'PC-6001'};
const canvas=$('map'),ctx=canvas.getContext('2d');
let works=[],variants=[],groups=[],width=1,height=1,scale=1,tx=0,ty=0,selected=null,hover=null;
const images=new Map(),pointers=new Map();let pending=0,frame=0,gesture=null,moved=false;
const slot=38,tile=29;
const labelOffsets=[{x:0,y:0}];for(let y=-300;y<=300;y+=12)for(let x=-300;x<=300;x+=12)labelOffsets.push({x,y});labelOffsets.sort((a,b)=>a.x*a.x+4*a.y*a.y-b.x*b.x-4*b.y*b.y);
let snapshotDate='',sideMode=false,timeLayout=null,starBounds=null,transition=null,projectionMix=0,cameraMotion=null,exploration=null,statusDefault='',hoverPoint=null;
// Views: Star and Timeline place catalog entries; Mechanics places surveyed variants. The Axes view was removed
// (author 2026-11-05): its measures became colors, the Input split and the list sort.
let view='star',atlas=null,atlasLoading=null,mechBounds=null,measureRange={},listSort='default',compare=null,coverage={},yearRange={first:1980,last:2026},workColors={};
// One color mode for every view, so a work keeps its color across view changes (author 2026-10-23).
const cameras={},chosenVariant=new Map(),VARIANTS_DIFFER='#d6dde0',MIXED='mixed',MEASURE_COLORS=['automation','isolation'];let colorMode='image',crossFade=null,crossSummary=null;
// Groups (trial 3): levels fine → coarse; a group card dims non-members, a hovered rule skeleton dims non-holders.
let clusterLevels=[],groupById=new Map(),variantById=new Map(),focusGroup=null,highlight=null,tokenIndex=null,highlightSeq=0,shownLevel=null,hoverGroup=null;
const groupLayers=[document.createElement('canvas'),document.createElement('canvas')],groupButtons=new Map();
const isVariantView=v=>v==='mechanics';
const points=()=>isVariantView(view)?variants:works;
const placed=p=>p.kind!=='variant'||p.mapped;
const viewName={star:'Categories',timeline:'Timeline',mechanics:'Mechanics'};
function targetOf(p,v){return v==='star'?{x:p.mapX,y:p.mapY}:v==='timeline'?{x:p.sideX,y:p.sideY}:{x:p.mechX,y:p.mechY};}
function boundsOf(v){return v==='star'?starBounds:v==='timeline'?timeLayout.bounds:mechBounds;}
function advanceCamera(now){
 if(!cameraMotion)return;
 const m=cameraMotion,u=m.duration?Math.min(1,(now-m.start)/m.duration):1,e=u*u*(3-2*u);
 scale=Math.exp(Math.log(m.from.scale)+(Math.log(m.to.scale)-Math.log(m.from.scale))*e);
 tx=width/2-(m.from.cx+(m.to.cx-m.from.cx)*e)*scale;ty=height/2-(m.from.cy+(m.to.cy-m.from.cy)*e)*scale;
 if(u===1){scale=m.to.scale;tx=m.to.tx;ty=m.to.ty;cameraMotion=null;m.done?.();}
}
function stopCamera(){advanceCamera(performance.now());cameraMotion=null;}
function moveCamera(target,done,instant=false){
 stopCamera();const center=v=>({...v,cx:(width/2-v.tx)/v.scale,cy:(height/2-v.ty)/v.scale});
 cameraMotion={start:performance.now(),duration:instant||matchMedia('(prefers-reduced-motion: reduce)').matches?0:520,from:center({scale,tx,ty}),to:center(target),done};advanceCamera(cameraMotion.start);redraw();
}
function nearestToCenter(pool){return pool.reduce((best,w)=>Math.hypot((w.x+tile/2)*scale+tx-width/2,(w.y+tile/2)*scale+ty-height/2)<Math.hypot((best.x+tile/2)*scale+tx-width/2,(best.y+tile/2)*scale+ty-height/2)?w:best);}
function rememberExploration(){
 if(exploration)return;
 const anchor=nearestToCenter(points().filter(placed));
 exploration={scale,tx,ty,sideMode,view,anchor,screenX:((anchor.x+tile/2)*scale+tx)/width,screenY:((anchor.y+tile/2)*scale+ty)/height,panel:!$('search-panel').hidden,scrollTop:$('results').scrollTop,focusIndex:[...$('results').children].indexOf(document.activeElement),width,height};
}
function yearText(d){return d?.date_start?d.date_start.slice(0,4)+(d.date_end.slice(0,4)!==d.date_start.slice(0,4)?'–'+d.date_end.slice(0,4):''):'Year unknown';}
function updateStatus(){
 if(hover&&!filtered(hover))hover=null;
 const w=hover,d=w?.chronology;
 const approx=d&&(d.placement_basis==='provisional'||d.certainty==='inferred')?'≈':'';
 const groupText=hoverGroup&&`Group: ${groupName(hoverGroup)} · ${hoverGroup.size_games} games — click to open`;
 const text=!w?(isVariantView(view)&&(groupText||highlight?.text)||statusDefault):w.kind==='variant'?`${w.title} · ${w.platform} · ${approx}${yearText(d)} · Input: ${w.inputFamily}`:`${w.title} · ${names[w.platform_name]||w.platform_name} · ${approx}${yearText(d)}${d?.placement_basis==='revised_edition'?' · revised':''}`;
 if($('count').textContent!==text)$('count').textContent=text;$('count').title=text;
}
function clearHover(){hover=null;hoverPoint=null;hoverGroup=null;canvas.style.cursor='grab';updateStatus();redraw();}
// The short label keeps the year's uncertainty visible; the long annotation repeated it (author 2026-10-24).
function dateText(w){const d=w.chronology;if(!d?.date_start)return 'Year unknown';const period=yearText(d);return period+' · '+(d.placement_basis==='provisional'?'Provisional year':d.placement_basis==='revised_edition'?'Revised edition':d.certainty==='inferred'?'Estimated release':'Release');}
function advanceProjection(now){
 if(!transition)return;
 const motion=transition,u=motion.duration?Math.min(1,(now-motion.start)/motion.duration):1,e=u*u*(3-2*u);
 const anchorX=motion.anchor.x,anchorY=motion.anchor.y;
 motion.items.forEach((w,i)=>{const from=motion.positions[i],to=targetOf(w,motion.view);w.x=from.x+(to.x-from.x)*e;w.y=from.y+(to.y-from.y)*e;if(u===1){w.x=to.x;w.y=to.y;}});
 // Compensate for the anchor's motion, preserving any concurrent pan or zoom.
 tx-=(motion.anchor.x-anchorX)*scale;ty-=(motion.anchor.y-anchorY)*scale;
 if(motion.groups){projectionMix=motion.mix+((sideMode?1:0)-motion.mix)*e;
  groups.forEach((g,i)=>{const from=motion.groups[i],to=sideMode?g.side:g.original;for(const key of ['x','y','w','h','labelX','labelY'])g[key]=from[key]+(to[key]-from[key])*e;});}
 $('time-key').hidden=projectionMix===0||isVariantView(view);$('time-key').style.opacity=projectionMix;
 if(u===1)transition=null;
}
function finishProjection(){if(transition)advanceProjection(transition.start+transition.duration);}
function morph(next,anchor){
 const items=points();
 transition={start:performance.now(),duration:matchMedia('(prefers-reduced-motion: reduce)').matches?0:720,anchor,mix:projectionMix,view:next,items,positions:items.map(w=>({x:w.x,y:w.y})),groups:isVariantView(next)?null:groups.map(g=>Object.fromEntries(['x','y','w','h','labelX','labelY'].map(k=>[k,g[k]])))};
 advanceProjection(transition.start);
}
// The counterpart of a point in the other family of views (catalog entry ↔ surveyed variant).
function counterpart(p,next){
 if(!p)return null;
 if(p.kind==='variant')return isVariantView(next)?p:p.work;
 if(!isVariantView(next))return p;
 const ids=coverage[p.id]?.variant_ids||[];const chosen=chosenVariant.get(p.id);
 return chosen&&ids.includes(chosen.id)?chosen:ids.length?variants.find(v=>v.id===ids[0]):null;
}
async function ensureAtlas(){
 if(atlas)return true;
 if(!atlasLoading){statusDefault='Loading mechanics data…';updateStatus();atlasLoading=loadAtlas().then(setupAtlas).catch(error=>{atlasLoading=null;throw error;});}
 try{await atlasLoading;setStatusDefault();updateStatus();return true;}catch(error){statusDefault=`Mechanics unavailable: ${error.message}`;updateStatus();$('hint').hidden=false;$('hint').textContent=`Mechanics could not be shown (${error.message}). Categories and Timeline still work.`;return false;}
}
async function switchView(next){
 if(next===view||!works.length)return;
 if(isVariantView(next)&&!await ensureAtlas())return;
 crossFade=null;stopCamera();advanceProjection(performance.now());closeCompare(false);closePick();
 cameras[view]={scale,tx,ty};
 const previous=view,from=points().filter(placed);
 if(isVariantView(next)===isVariantView(previous)){
  const pool=from.filter(filtered).length?from.filter(filtered):from;
  const anchor=selected&&placed(selected)?selected:nearestToCenter(pool);
  view=next;sideMode=view==='timeline';mapBounds=boundsOf(view);morph(next,anchor);
 }else{
  // Different point sets: keep the reference point at the same place on screen; never invent a position.
  const anchor=selected&&from.includes(selected)?selected:from.length?nearestToCenter(from.filter(filtered).length?from.filter(filtered):from):null;
  const sx=anchor?(anchor.x+tile/2)*scale+tx:width/2,sy=anchor?(anchor.y+tile/2)*scale+ty:height/2;
  const target=counterpart(anchor,next),kept=selected;if(focusGroup)closeDetail();
  const before=matchMedia('(prefers-reduced-motion: reduce)').matches?null:from.map(p=>({p,x:(p.x+tile/2)*scale+tx,y:(p.y+tile/2)*scale+ty,color:colorOf(p),size:dotSize(p)}));
  view=next;sideMode=view==='timeline';projectionMix=sideMode?1:0;
  for(const p of points()){const t=targetOf(p,view);p.x=t.x;p.y=t.y;}
  for(const g of groups){const to=sideMode?g.side:g.original;for(const key of ['x','y','w','h','labelX','labelY'])g[key]=to[key];}
  mapBounds=boundsOf(view);const camera=cameras[view];
  if(target&&placed(target)){scale=camera?.scale??fitScale(mapBounds);tx=sx-(target.x+tile/2)*scale;ty=sy-(target.y+tile/2)*scale;}
  else if(camera){scale=camera.scale;tx=camera.tx;ty=camera.ty;}else fit(mapBounds);
  if(kept)reselect(kept);
  if(before)crossFade=crossBetween(before,sx,sy);
 }
 updateViewControls();clearHover();updateSearch();redraw();
}
// Moving between the catalog views and the Mechanics views: each catalog entry travels to its surveyed variants
// (splitting when there are several) and back; entries without a counterpart fade out, new ones fade in. The
// motion runs in screen space between the two cameras; the reference point does not move.
const dotSize=p=>1.25+(parseInt((p.hash||p.id).slice(0,2),16)%5)*.25;
let workById=null;
function linkedTo(p){
 if(p.kind==='variant'){workById??=new Map(works.map(w=>[w.id,w]));return p.workIds.map(id=>workById.get(id)).filter(w=>w&&placed(w));}
 return (coverage[p.id]?.variant_ids||[]).map(id=>variantById.get(id)).filter(v=>v&&placed(v));
}
function crossBetween(before,ax,ay){
 const items=[],reached=new Set(),diag=Math.hypot(width,height),delay=(x,y)=>220*Math.min(1,Math.hypot(x-ax,y-ay)/diag);
 const screen=p=>({x:(p.x+tile/2)*scale+tx,y:(p.y+tile/2)*scale+ty});
 for(const b of before){const to=linkedTo(b.p);if(!to.length)items.push({from:b,delay:delay(b.x,b.y)});for(const d of to){items.push({from:b,to:d,delay:delay(b.x,b.y)});reached.add(d);}}
 for(const d of points())if(placed(d)&&!reached.has(d)){const s=screen(d);items.push({to:d,delay:delay(s.x,s.y)});}
 const split=new Set(items.filter(i=>i.from&&i.to).map(i=>i.from.p)).size;
 crossSummary={moves:items.filter(i=>i.from&&i.to).length,sources:split,fadeOut:items.filter(i=>!i.to).length,fadeIn:items.filter(i=>!i.from).length};
 return {start:performance.now(),duration:matchMedia('(prefers-reduced-motion: reduce)').matches?0:820,items};
}
function drawCross(now){
 const t=now-crossFade.start;let running=false;
 for(const it of crossFade.items){
  const u=crossFade.duration?Math.min(1,Math.max(0,(t-it.delay)/crossFade.duration)):1,e=u*u*(3-2*u);if(u<1)running=true;
  const to=it.to&&{x:(it.to.x+tile/2)*scale+tx,y:(it.to.y+tile/2)*scale+ty,color:colorOf(it.to),size:dotSize(it.to)},from=it.from;
  const x=from&&to?from.x+(to.x-from.x)*e:(from||to).x,y=from&&to?from.y+(to.y-from.y)*e:(from||to).y;
  if(x<-20||y<-20||x>width+20||y>height+20)continue;
  // Colors cross-fade (one color mode, but a variant and its catalog entry can differ, e.g. Platform).
  for(const [end,a]of [[from,from&&to?1-e:1-e],[to,e]]){if(!end||a<=0)continue;ctx.globalAlpha=a;ctx.fillStyle=end.color;ctx.save();ctx.shadowColor=end.color;ctx.shadowBlur=5;ctx.beginPath();ctx.arc(x,y,end.size,0,Math.PI*2);ctx.fill();ctx.restore();}
 }
 ctx.globalAlpha=1;
 if(!running)crossFade=null;
}
function reselect(p){
 if(p.kind==='variant'){if(isVariantView(view))return select(p);return p.work?select(p.work):closeDetail();}
 if(!isVariantView(view))return select(p);
 const ids=coverage[p.id]?.variant_ids||[];
 if(ids.length===1)return select(variants.find(v=>v.id===ids[0]));
 if(chosenVariant.has(p.id))return select(chosenVariant.get(p.id));
 showWorkInMechanics(p);
}
// Narrow screens use short button names so every control stays on screen.
function label(id,long,short){const b=$(id);b.textContent=width<600?short:long;if(width<600)b.setAttribute('aria-label',long);else b.removeAttribute('aria-label');}
function updateViewControls(){
 // The views are peers: one is pressed; pressing it again does nothing (author 2026-10-23).
 label('categories','Categories','Cat');label('projection','Timeline','Time');label('search-open','Search','Find');label('mechanics','Mechanics','Mech');
 for(const [id,v]of [['categories','star'],['projection','timeline'],['mechanics','mechanics']])$(id).setAttribute('aria-pressed',String(view===v));
 $('mech-key').hidden=view!=='mechanics';
 $('time-key').hidden=!sideMode;$('time-key').style.opacity=projectionMix;
 $('color-mode').value=colorMode;updateLegend();
 $('hint').firstChild.textContent=isVariantView(view)?'Choose a point to see similar games.':'Choose a category to explore.';
}

let mapBounds={x:-1600,y:-1200,w:3200,h:2400};
function filtered(w){return (!$('play-only').checked||w.link_type==='play')&&w.title.toLocaleLowerCase().includes($('query').value.trim().toLocaleLowerCase());}
function visibleWorks(){return points().filter(p=>placed(p)&&filtered(p));}
function redraw(){if(!frame)frame=requestAnimationFrame(draw);}
function requestImage(w){const key=w.image_url;if(images.has(key)||pending>=16||key==='undefined'||!key)return;const im=new Image();images.set(key,{im,state:'loading'});pending++;let released=false;const release=()=>{if(!released){released=true;pending--;}};const timer=setTimeout(()=>{release();if(images.get(key).state==='loading')images.get(key).state='failed';redraw();},15000);im.onload=()=>{clearTimeout(timer);images.get(key).state='ready';release();redraw();};im.onerror=()=>{clearTimeout(timer);images.get(key).state='failed';release();redraw();};im.src=key;}

// Color is independent of position; each mode has a legend.
function colorOf(p){
 const mode=colorMode;
 if(mode==='image')return p.starColor||NEUTRAL;
 if(mode==='year')return yearColor(p.year,yearRange);
 if(mode==='platform')return p.kind==='variant'?workColors.variant[p.platform]:workColors.catalog[p.platform_name]||NEUTRAL;
 if(mode==='input')return INPUT_COLORS[p.inputFamily]||NEUTRAL;
 // Automation or Isolation (None was removed by the author, 2026-11-05).
 const v=p.kind==='variant'?p.axes[mode]?.value:p.measures?.[mode];return v===MIXED?VARIANTS_DIFFER:rampColor(v,measureRange[mode]?.lo,measureRange[mode]?.hi);
}
function updateLegend(){
 const mode=colorMode,legend=$('legend');legend.replaceChildren();
 const item=(color,label)=>{const s=document.createElement('span');s.style.setProperty('--swatch',color);s.textContent=label;legend.append(s);};
 if(mode==='image'){legend.hidden=true;return;}
 legend.hidden=false;const title=document.createElement('strong');
 title.textContent=mode==='year'?'Year':mode==='platform'?(isVariantView(view)?'Platform (surveyed version)':'Catalog category'):mode==='input'?'Input':atlas.layouts.axes[mode].label;legend.append(title);
 // Year colors are continuous, so the legend is a ramp with the end years rather than a few swatches.
 if(mode==='year'){const ramp=document.createElement('i');ramp.className='ramp';const span=yearRange.last-yearRange.first||1;
  ramp.style.background=`linear-gradient(90deg,${Array.from({length:9},(_,i)=>yearColor(yearRange.first+span*i/8,yearRange)).join(',')})`;
  ramp.setAttribute('role','img');ramp.setAttribute('aria-label',`from ${yearRange.first} (blue) to ${yearRange.last} (orange)`);
  const range=document.createElement('b');range.className='year-range';range.append(String(yearRange.first),ramp,String(yearRange.last));legend.append(range);item(NEUTRAL,'unknown');const n=document.createElement('em');n.textContent='first year of a range';legend.append(n);}
 else if(mode==='platform'){const used=new Set(points().map(p=>p.kind==='variant'?p.platform:p.platform_name));for(const [k,c]of Object.entries(isVariantView(view)?workColors.variant:workColors.catalog))if(used.has(k))item(c,isVariantView(view)?k:names[k]||k);}
 else if(mode==='input'){const used=new Set(points().map(p=>p.inputFamily));for(const [k,c]of Object.entries(INPUT_COLORS))if(used.has(k))item(c,k);const n=document.createElement('em');n.textContent='kinds: press, hold, point, …';legend.append(n);}
 // Measures share the Year legend's ramp form, with their own hues and end labels.
 else if(MEASURE_COLORS.includes(mode)){const {lo,hi}=measureRange[mode],ramp=document.createElement('i');ramp.className='ramp';
  ramp.style.background=`linear-gradient(90deg,${Array.from({length:9},(_,i)=>rampColor(lo+(hi-lo)*i/8,lo,hi)).join(',')})`;
  const ends=mode==='automation'?['all by input','all automatic']:[formatAxisValue(mode,lo)+' close',formatAxisValue(mode,hi)+' isolated'];
  ramp.setAttribute('role','img');ramp.setAttribute('aria-label',`from ${ends[0]} (violet) to ${ends[1]} (yellow-green)`);
  const range=document.createElement('b');range.className='year-range';range.append(ends[0],ramp,ends[1]);legend.append(range);
  if(!isVariantView(view))item(VARIANTS_DIFFER,'variants differ');item(NEUTRAL,isVariantView(view)?'unknown':'not compared');const n=document.createElement('em');n.textContent=AXIS_NOTES[mode];legend.append(n);}
}
function draw(now){frame=0;advanceCamera(now);advanceProjection(now);
 if(crossFade){ctx.setTransform(devicePixelRatio,0,0,devicePixelRatio,0,0);ctx.clearRect(0,0,width,height);for(const g of groups)g.button.hidden=true;for(const b of groupButtons.values())b.hidden=true;drawCross(now);redraw();return;}if(hoverPoint&&!pointers.size){hover=hit(hoverPoint.x,hoverPoint.y);hoverGroup=hover?null:groupAt(hoverPoint.x,hoverPoint.y);}updateStatus();ctx.setTransform(devicePixelRatio,0,0,devicePixelRatio,0,0);ctx.clearRect(0,0,width,height);let waiting=false;
 if(projectionMix>0&&!isVariantView(view))drawTime();
 if(view==='mechanics'&&clusterLevels.length)drawGroups();
 if(selected?.kind==='variant'&&isVariantView(view))drawRelations(selected);
 // Every light is a catalog entry or a surveyed variant; there are no decorative background stars.
 const reveal=Math.max(0,Math.min(1,(scale-1.05)/.8)),related=new Set(selected?.kind==='variant'?closeNeighbors(selected.id).map(n=>n.variant_id):[]);
 for(const w of points()){if(!placed(w))continue;const x=w.x*scale+tx,y=w.y*scale+ty,s=tile*scale,cx=x+s/2,cy=y+s/2;if(x+s<0||y+s<0||x>width||y>height)continue;
 const lit=!isVariantView(view)||(highlight?highlight.ids.has(w.id):focusGroup?focusGroup.set.has(w.id):true);
 const match=filtered(w)&&lit,active=selected===w||hover===w;ctx.globalAlpha=match?1:.12;
 const size=1.25+(parseInt((w.hash||w.id).slice(0,2),16)%5)*.25;
 ctx.fillStyle=colorOf(w);
 if(match){ctx.save();ctx.shadowColor=ctx.fillStyle;ctx.shadowBlur=active?12:5;ctx.beginPath();ctx.arc(cx,cy,active?size+1.5:size,0,Math.PI*2);ctx.fill();ctx.restore();}else {ctx.beginPath();ctx.arc(cx,cy,size,0,Math.PI*2);ctx.fill();}
 if(reveal>0&&match){requestImage(w);const cached=images.get(w.image_url);ctx.globalAlpha=reveal;ctx.fillStyle='#1b242a';ctx.fillRect(x,y,s,s);if(cached?.state==='ready'){const im=cached.im,ratio=Math.min(s/im.width,s/im.height);ctx.drawImage(im,x+(s-im.width*ratio)/2,y+(s-im.height*ratio)/2,im.width*ratio,im.height*ratio);}else{ctx.fillStyle='#b9c7cb';ctx.font='11px system-ui';ctx.textAlign='center';ctx.fillText(w.title.slice(0,6),cx,cy+3);if(!cached&&w.image_url!=='undefined'&&w.image_url)waiting=true;}
  // The color mode stays readable once a point becomes a screenshot: a thin square frame in the point's color
  // (not in Image mode, where the color comes from the screenshot itself; author 2026-11-05).
  if(colorMode!=='image'){ctx.strokeStyle=colorOf(w);ctx.lineWidth=1;ctx.strokeRect(x+.5,y+.5,s-1,s-1);}}
 if(related.has(w.id)&&match){ctx.globalAlpha=1;ctx.strokeStyle='#8fc7d8';ctx.setLineDash([3,3]);ctx.lineWidth=1;ctx.beginPath();ctx.arc(cx,cy,reveal>0?s*.7:8,0,Math.PI*2);ctx.stroke();ctx.setLineDash([]);}
 if(match&&highlight&&isVariantView(view)){ctx.globalAlpha=1;ctx.strokeStyle='#9fe0b5';ctx.lineWidth=1.2;ctx.beginPath();ctx.arc(cx,cy,reveal>0?s*.66:6,0,Math.PI*2);ctx.stroke();}
 if(active){ctx.globalAlpha=1;ctx.strokeStyle='#e5b97f';ctx.lineWidth=1;ctx.beginPath();ctx.arc(cx,cy,reveal>0?s*.76:9,0,Math.PI*2);ctx.stroke();}
 if((scale>=2.1||active)&&match){ctx.globalAlpha=1;ctx.fillStyle='#d9e0e1';ctx.font='11px system-ui';ctx.textAlign='center';ctx.save();ctx.beginPath();ctx.rect(cx-46*scale/2,y+s+2,46*scale,18);ctx.clip();ctx.fillText(w.title,cx,y+s+14);ctx.restore();}}
 ctx.globalAlpha=1;drawLabels();drawGroupLabels(reveal);
 if(cameraMotion||transition||(waiting&&pending<16))redraw();
}
// Variants of the same game are joined by thin lines only while one of them is selected.
// In Mechanics the selected game is also joined to its nearest games; thicker = closer in the original distance,
// so a long line shows a similar game that the 2D layout placed far away.
function drawRelations(v){
 if(!placed(v))return;const line=o=>{ctx.beginPath();ctx.moveTo((v.x+tile/2)*scale+tx,(v.y+tile/2)*scale+ty);ctx.lineTo((o.x+tile/2)*scale+tx,(o.y+tile/2)*scale+ty);ctx.stroke();};
 ctx.save();ctx.strokeStyle='#e5b97f';ctx.globalAlpha=.45;ctx.lineWidth=.8;
 for(const o of variants.filter(o=>o!==v&&o.game===v.game&&placed(o)))line(o);
 if(view==='mechanics'){ctx.strokeStyle='#8fc7d8';ctx.globalAlpha=.7;for(const e of closeNeighbors(v.id)){const o=variantById.get(e.variant_id);if(!o||!placed(o))continue;ctx.lineWidth=.8+3.2*(1-e.distance);line(o);}}
 ctx.restore();
}
// Group areas: each member contributes a disc on one shared layer, so overlapping discs do not darken.
// Stable groups get their own color and a name; unstable groups are a faint gray area without a name.
// While a group card is open, its own level stays drawn, whatever the zoom.
function currentLevel(){if(focusGroup)return clusterLevels.find(l=>l.id===focusGroup.group.level);const r=scale/fitScale(mechBounds),n=clusterLevels.length;return clusterLevels[r<1.8?n-1:r<3.5?Math.min(1,n-1):0];}
const groupRadius=()=>Math.max(18,34*scale);
function drawGroups(){
 const level=currentLevel();shownLevel=level;const radius=groupRadius();
 const paint=(i,groups,color,alpha)=>{const layer=groupLayers[i];if(layer.width!==canvas.width||layer.height!==canvas.height){layer.width=canvas.width;layer.height=canvas.height;}
  const c=layer.getContext('2d');c.setTransform(devicePixelRatio,0,0,devicePixelRatio,0,0);c.clearRect(0,0,width,height);
  for(const g of groups){c.fillStyle=color(g);c.beginPath();
   for(const p of g.points){if(!placed(p))continue;const x=(p.x+tile/2)*scale+tx,y=(p.y+tile/2)*scale+ty;if(x<-radius||y<-radius||x>width+radius||y>height+radius)continue;c.moveTo(x+radius,y);c.arc(x,y,radius,0,Math.PI*2);}c.fill();}
  ctx.save();ctx.setTransform(1,0,0,1,0,0);ctx.globalAlpha=alpha;ctx.drawImage(layer,0,0);ctx.restore();};
 paint(0,level.clusters,g=>g.color,.28*(focusGroup?.4:1));
 if(hoverGroup&&level.clusters.includes(hoverGroup))paint(1,[hoverGroup],g=>g.color,.3);
}
// The group whose shaded area is under a screen position (the nearest member disc), in Mechanics only.
function groupAt(x,y){
 if(view!=='mechanics'||transition||!shownLevel)return null;const radius=groupRadius();let best=null,bestD=radius;
 for(const g of shownLevel.clusters)for(const p of g.points){if(!placed(p))continue;const d=Math.hypot(x-((p.x+tile/2)*scale+tx),y-((p.y+tile/2)*scale+ty));if(d<=bestD){bestD=d;best=g;}}
 return best;
}
function groupButton(g){
 if(groupButtons.has(g.id))return groupButtons.get(g.id);
 const b=el('button',groupName(g),'glabel');b.append(el('span',' '+g.size_games));b.title=`${groupName(g,3)} · ${g.size_games} games · generated from shared rule skeletons, not a genre`;b.setAttribute('aria-label','Group: '+b.title);
 b.style.setProperty('--group',g.color);b.onclick=()=>openGroup(g);b.hidden=true;$('group-labels').append(b);g.labelWidth=Math.min(240,b.textContent.length*6.6+14);groupButtons.set(g.id,b);return b;
}
// Names sit on the group's representative member; larger groups win when names would overlap, and names
// give way to revealed screenshots.
function drawGroupLabels(reveal){
 const show=view==='mechanics'&&!transition&&reveal===0&&shownLevel;const occupied=[];
 for(const b of groupButtons.values())b.hidden=true;if(!show)return;
 for(const g of [...shownLevel.clusters].sort((a,b)=>b.size_variants-a.size_variants)){
  if(!g.name_tokens.length)continue; // no distinctive rule, so no name on the map; the area still opens the group
  const p=g.rep;if(!placed(p))continue;const x=(p.x+tile/2)*scale+tx,y=(p.y+tile/2)*scale+ty-16,b=groupButton(g),w=g.labelWidth;
  if(x-w/2<4||x+w/2>width-4||y<24||y>height-90||occupied.some(o=>Math.abs(o.x-x)<(o.w+w)/2+4&&Math.abs(o.y-y)<24))continue;
  occupied.push({x,y,w});b.style.left=x+'px';b.style.top=y+'px';b.style.maxWidth=w+'px';b.hidden=false;}
}
function drawLabels(){
 const labels=[],reveal=Math.max(0,Math.min(1,(scale-1.05)/.8));
 const imageBoxes=reveal>0?works.filter(filtered).map(w=>({x:w.x*scale+tx,y:w.y*scale+ty,w:tile*scale,h:tile*scale+((scale>=2.1||w===selected||w===hover)?20:0)})).filter(b=>b.x+b.w>=0&&b.y+b.h>=0&&b.x<=width&&b.y<=height):[];
 const overlapsImage=(x,cy,w,h)=>imageBoxes.some(b=>x+w/2>b.x-5&&x-w/2<b.x+b.w+5&&cy+h/2>b.y-5&&cy-h/2<b.y+b.h+5);
 for(const g of groups){
  const mapLabel=g.labelX*scale+tx,sideLabel=width<600?80:110,x=mapLabel+(sideLabel-mapLabel)*projectionMix,y=(g.labelY+14.5*(1-projectionMix))*scale+ty-(5+tile/2*scale*reveal)*(1-projectionMix);
  g.button.hidden=isVariantView(view)||(sideMode&&g.small&&scale<.1)||x<-60||x>width+60||y<15||y>height-100*projectionMix;
  if(!g.button.hidden)labels.push({g,x,y});
 }
 const occupied=[];
 for(const label of (projectionMix<1?[...labels].sort((a,b)=>Number(a.g.small)-Number(b.g.small)):[])){
  const w=label.g.textWidth,h=26;
  for(const offset of labelOffsets){const x=Math.max(w/2+6,Math.min(width-w/2-6,label.x+offset.x)),cy=Math.max(h/2+8,Math.min(height-h/2-90,label.y-h/2+offset.y));
   if(overlapsImage(x,cy,w,h)||occupied.some(p=>Math.abs(p.x-x)<(p.w+w)/2+4&&Math.abs(p.y-cy)<h+4))continue;
   label.mapX=x;label.mapY=cy+h/2;occupied.push({x,y:cy,w});break;
  }
  if(label.mapX===undefined)for(const offset of labelOffsets){const x=Math.max(w/2+6,Math.min(width-w/2-6,label.x+offset.x)),cy=Math.max(h/2+8,Math.min(height-h/2-90,label.y-h/2+offset.y));
   if(overlapsImage(x,cy,w,h)||occupied.some(p=>Math.abs(p.x-x)<(p.w+w)/2+1&&Math.abs(p.y-cy)<h+1))continue;
   label.mapX=x;label.mapY=cy+h/2;occupied.push({x,y:cy,w});break;
  }
 }
 if(reveal===0&&projectionMix<1&&width<600&&labels.some(label=>label.mapX===undefined)){
  const ordered=[...labels].sort((a,b)=>a.x-b.x),split=Math.ceil(ordered.length/2);
  for(const [column,items]of [ordered.slice(0,split),ordered.slice(split)].entries())for(const row of spreadLabels(items.map(label=>({label,y:label.y-13})),21,height-110,30)){row.label.mapX=width*(column?.75:.25);row.label.mapY=row.displayY+13;}
 }
 const resolved=spreadLabels(labels,22,height-110);
 ctx.save();ctx.strokeStyle='#617987';ctx.lineWidth=.7;ctx.globalAlpha=.55*projectionMix;
 for(const label of resolved){
  const {g,y}=label,x=label.x+((label.mapX??label.x)-label.x)*(1-projectionMix),displayY=y+((label.mapY??y)-y)*(1-projectionMix)+(label.displayY-y)*projectionMix;
  const labelWidth=g.textWidth;
  const labelHeight=26+6*projectionMix,centerY=displayY-labelHeight*(.5-.5*projectionMix);
  // Never cover a revealed screenshot, including while layouts are morphing.
  if(overlapsImage(x,centerY,labelWidth,labelHeight)){g.button.hidden=true;continue;}
  g.button.style.left=x+'px';g.button.style.top=displayY+'px';g.button.style.width=labelWidth+'px';g.button.style.minHeight=(26+6*projectionMix)+'px';g.button.style.transform=`translate(-50%,-${100-50*projectionMix}%)`;
  g.button.dataset.meanY=String(y);g.button.dataset.displayY=String(displayY);
  if(projectionMix<1&&Math.hypot(x-label.x,displayY-y)>12){ctx.globalAlpha=.3*(1-projectionMix);ctx.beginPath();ctx.moveTo(x,displayY-13);ctx.lineTo(label.x,y+5);ctx.stroke();ctx.globalAlpha=.55*projectionMix;}
  if(projectionMix>0&&Math.abs(displayY-y)>.5){const edge=x+labelWidth/2+4;ctx.beginPath();ctx.moveTo(edge,displayY);ctx.lineTo(edge+12,y);ctx.lineTo(edge+24,y);ctx.stroke();}
 }
 ctx.restore();
}
function drawTime(){
 const step=scale<.4?5:scale<1?2:1,axisY=height-92;
 ctx.save();ctx.strokeStyle='#37505e';ctx.lineWidth=1;ctx.fillStyle='#8fa8b7';ctx.font='11px ui-monospace,monospace';ctx.textAlign='center';
 for(let year=timeLayout.first;year<=timeLayout.last;year++){if(year%step)continue;const x=(year-timeLayout.first)*150*scale+tx+tile*scale/2;if(x<30||x>width-30)continue;ctx.globalAlpha=.3*projectionMix;ctx.beginPath();ctx.moveTo(x,16);ctx.lineTo(x,axisY-10);ctx.stroke();ctx.globalAlpha=projectionMix;ctx.fillText(year,x,axisY+6);}
 for(const lane of timeLayout.lanes){const y=(lane.y+lane.h)*scale+ty;ctx.globalAlpha=.2*projectionMix;ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(width,y);ctx.stroke();}ctx.restore();
}
function resize(){stopCamera();const r=canvas.getBoundingClientRect();if(r.width){width=r.width;height=r.height;}else{width=innerWidth;}canvas.width=Math.round(width*devicePixelRatio);canvas.height=Math.round(height*devicePixelRatio);if(works.length)updateViewControls();redraw();}
function fitScale(box){return Math.max(sideMode?.025:.07,Math.min((width-60)/box.w,(height-(sideMode?130:0)-90)/box.h,4));}
function fitTarget(box){
 const next=fitScale(box),availableHeight=height-(sideMode?130:0);
 return {scale:next,tx:(width-box.w*next)/2-box.x*next,ty:(availableHeight-box.h*next)/2-box.y*next+12};
}
function fit(box,animate=false){
 stopCamera();finishProjection();const target=fitTarget(box);
 if(animate){clearHover();moveCamera(target);}else{scale=target.scale;tx=target.tx;ty=target.ty;redraw();}
}

function home(){fit(mapBounds);}
function zoom(factor,cx=width/2,cy=height/2){stopCamera();const next=Math.max(sideMode?.025:.07,Math.min(6,scale*factor));tx=cx-(cx-tx)*next/scale;ty=cy-(cy-ty)*next/scale;scale=next;redraw();}
function hitAll(x,y){const found=[];for(const w of points()){if(!placed(w)||!filtered(w))continue;const d=Math.hypot(x-((w.x+tile/2)*scale+tx),y-((w.y+tile/2)*scale+ty));const radius=scale>1.05?tile*scale*.72:12;if(d<=radius)found.push({w,d});}return found.sort((a,b)=>a.d-b.d);}
function hit(x,y){return hitAll(x,y)[0]?.w||null;}

// Details. Catalog entries keep the original panel; variants add the mechanics section.
function fillCommon(w,image,link){
 $('catalog-note').hidden=true;$('out').classList.remove('source');
 const im=$('detail-image');im.hidden=!image||image==='undefined';$('image-note').hidden=!im.hidden;im.alt=w.title+' — screenshot';if(!im.hidden)im.src=image;else im.removeAttribute('src');
 $('out').hidden=!link||link.link_url==='undefined';$('link-note').hidden=!$('out').hidden;if(!$('out').hidden)$('out').href=link.link_url;$('out').textContent=link?.link_type==='play'?'Play ↗':'Visit page ↗';
}
// A surveyed work outside the catalog has no image or play link: say so instead of "could not load", and link
// the source the survey read.
function markOutsideCatalog(v){
 if(v.work)return;$('image-note').hidden=true;$('catalog-note').hidden=false;$('link-note').hidden=true;
 const url=v.sourceUrls[0];$('out').hidden=!url;if(url){$('out').href=url;$('out').textContent='Source ↗';$('out').classList.add('source');}
}
function select(w){
 if(w.kind==='variant')return selectVariant(w);
 selected=w;focusGroup=null;setHighlight(null);closeCompare(false);$('detail').hidden=false;$('mech').hidden=true;document.body.classList.add('detail-open');$('detail').classList.remove('mech');$('detail-title').textContent=w.title;$('detail-date').textContent=dateText(w);$('detail-group').textContent=(names[w.platform_name]||w.platform_name);$('detail-color').style.setProperty('--swatch',w.starColor);$('detail-color').hidden=w.colorStatus==='extracted';$('detail-color').textContent=w.colorStatus==='monochrome'?'Little color in this image':'Image colors unavailable';fillCommon(w,w.image_url,w);history.replaceState(null,'','#work='+w.id);$('hint').hidden=true;$('close').focus({preventScroll:true});redraw();}
$('detail-image').onerror=()=>{$('detail-image').hidden=true;$('image-note').hidden=false;};
const el=(tag,text,cls)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=text;if(cls)e.className=cls;return e;};
function selectVariant(v){
 selected=v;focusGroup=null;setHighlight(null);closeCompare(false);if(v.work)chosenVariant.set(v.work.id,v);
 $('detail').hidden=false;$('detail-group').textContent='MECHANICS · '+v.platform;$('detail-title').textContent=v.title;
 $('detail-date').textContent=`Variant ${v.targetText} · ${v.work?dateText(v.work):'Year unknown'}`;$('detail-color').hidden=true;
 fillCommon(v,v.image_url,v.work);markOutsideCatalog(v);renderMechanics(v);document.body.classList.add('detail-open');$('detail').classList.add('mech');history.replaceState(null,'','#view='+view+'&variant='+encodeURIComponent(v.id));$('hint').hidden=true;$('close').focus({preventScroll:true});redraw();
}
// Only neighbors closer than the generator's close_limit count as similar (author 2026-11-05).
function closeNeighbors(id){return (atlas?.neighbors.variants[id]?.nearest||[]).filter(e=>e.close!==false);}
function variantButton(v,label){const b=el('button',label||v.title,'near');b.append(el('small',v.platform+' · '+v.targetText));b.onclick=()=>go(v);return b;}
function renderMechanics(v){
 const mech=$('mech');mech.hidden=false;mech.replaceChildren();
 if(v.authorOnly)mech.append(el('p','Based only on the author’s statements; no materials survive and the implementation is not checked.','mech-warn'));
 const siblings=variants.filter(o=>o.game===v.game);
 if(siblings.length>1){mech.append(el('h2','Variants of this game'));const row=el('div',undefined,'variant-row');for(const o of siblings){const b=el('button',o.targetText);if(o===v)b.setAttribute('aria-current','true');b.onclick=()=>go(o);row.append(b);}mech.append(row);}
 const n=atlas.neighbors.variants[v.id];
 mech.append(el('h2','Similar games'));
 const list=el('ol',undefined,'nearest'),close=closeNeighbors(v.id);
 if(!close.length)mech.append(el('p','No close games','mech-note'));
 for(const entry of close){const o=variants.find(x=>x.id===entry.variant_id),li=el('li');li.append(variantButton(o));
  li.append(similarityBar(entry));
  const reasons=el('ul');for(const r of entry.reasons){const item=el('li');item.append(el('b',CATEGORY_NAMES[r.category]),tokenList(r.shared.slice(0,3),Math.max(0,r.shared.length-3),v));reasons.append(item);}
  li.append(reasons);const c=el('button','Compare','compare');c.onclick=()=>openCompare(v,o);li.append(c);
  const det=el('details');det.append(el('summary','Distance'),el('p',`${entry.distance.toFixed(3)} on 0–1 (0 = same feature sets) · ${entry.profile}. Not a probability.`));li.append(det);list.append(li);}
 if(close.length)mech.append(list);if(n.shortfall_reason&&close.length===n.nearest.length)mech.append(el('p','Fewer than 3 comparable games: '+n.shortfall_reason,'mech-note'));
 // The groups this game is in, smallest first; a group repeated unchanged at a coarser level is listed once.
 // Level names (Fine/Middle/Coarse) only steer the map by zoom, so the detail leaves them out (author, 2026-10-24).
 if(clusterLevels.length){mech.append(el('h2','Groups'));const ul=el('ul',undefined,'plain groups'),seen=new Set();
  for(const level of clusterLevels){const g=v.groups[level.id],key=g&&[...g.members].sort().join();if(!g||seen.has(key))continue;seen.add(key);
   const li=el('li'),b=el('button',groupName(g,3),'near');b.append(el('small',`${g.size_games} games`));b.onclick=()=>openGroup(g);li.append(b);ul.append(li);}
  if(!seen.size)ul.append(el('li','Not in a group','mech-note'));
  mech.append(ul,el('p','Groups come from the original distances. A name lists rule skeletons most members share; it is a generated summary, not a genre.','mech-note'));}
 if(n.same_game.length){mech.append(el('h2','Other variants (same game)'));const ul=el('ul',undefined,'plain');for(const e of n.same_game){const li=el('li');li.append(variantButton(variants.find(x=>x.id===e.variant_id)));ul.append(li);}mech.append(ul);}
 mech.append(el('h2','Measures'));const axes=el('dl',undefined,'axes-values');
 for(const [id,meta]of Object.entries(atlas.layouts.axes)){const a=v.axes[id];const dd=el('dd',a.value===null?'Not available: '+a.null_reason:formatAxisValue(id,a.value));if(AXIS_NOTES[id])dd.append(el('small',AXIS_NOTES[id],'axis-note'));axes.append(el('dt',meta.label),dd);}mech.append(axes);
 const structure=el('details',undefined,'structure');structure.append(el('summary','Rule structure'));structure.ontoggle=async()=>{if(!structure.open||structure.dataset.loaded)return;structure.dataset.loaded='1';const body=el('p','Loading…');structure.append(body);try{const f=(await atlas.features())[v.id];body.remove();for(const c of CATEGORIES){const tokens=Object.keys(f.categories[c]);const sec=el('div',undefined,'cat');sec.append(el('h3',CATEGORY_NAMES[c]));sec.append(tokens.length?tokenList(tokens,0,v):el('p','None (confirmed absent)'));structure.append(sec);}}catch(e){body.textContent='Could not load features: '+e.message;}};mech.append(structure);
}
// A catalog entry reached in Mechanics without a single placed variant: never fake a position.
function showWorkInMechanics(w){
 selected=null;focusGroup=null;setHighlight(null);closeCompare(false);$('detail').hidden=false;$('detail-group').textContent='MECHANICS';$('detail-title').textContent=w.title;$('detail-date').textContent=dateText(w);$('detail-color').hidden=true;fillCommon(w,w.image_url,w);
 const mech=$('mech');mech.hidden=false;mech.replaceChildren();const c=coverage[w.id];document.body.classList.add('detail-open');$('detail').classList.add('mech');
 if(c?.status==='compared'){mech.append(el('h2','Choose a variant'),el('p','This game has several surveyed variants. Choose one; the viewer does not guess a standard version.','mech-note'));const ul=el('ul',undefined,'plain');for(const id of c.variant_ids){const li=el('li');li.append(variantButton(variants.find(v=>v.id===id)));ul.append(li);}mech.append(ul);}
 else{mech.append(el('h2','Not mapped in Mechanics'),el('p',c?.status==='out_of_scope'?`Not compared: recorded as ${c.kind.join(', ').replaceAll('_',' ')}, outside the game-mechanics survey.`:'Not compared: no surveyed variant.','mech-note'));}
 const row=el('div',undefined,'variant-row');for(const [v,label]of [['star','Show in Categories'],['timeline','Show in Timeline']]){const b=el('button',label);b.onclick=()=>{const work=w;switchView(v).then(()=>go(work));};row.append(b);}mech.append(row);
 history.replaceState(null,'','#view='+view+'&work='+w.id);$('close').focus({preventScroll:true});redraw();
}
// Rule skeletons in the detail light every variant that has them (features load on first use).
async function tokenHolders(token){
 if(!tokenIndex){const f=await atlas.features(),index=new Map();for(const [id,v]of Object.entries(f))for(const toks of Object.values(v.categories))for(const t of Object.keys(toks)){if(!index.has(t))index.set(t,new Set());index.get(t).add(id);}tokenIndex=index;}
 return tokenIndex.get(token)||new Set();
}
async function setHighlight(token){
 const seq=++highlightSeq;if(!token){if(highlight){highlight=null;updateStatus();redraw();}return;}
 let ids;try{ids=await tokenHolders(token);}catch{return;}if(seq!==highlightSeq)return;
 const games=new Set([...ids].map(id=>variantById.get(id)?.game));
 highlight={token,ids,text:`${tokenText(token)} — ${ids.size} of ${variants.length} variants (${games.size} games)`};updateStatus();redraw();
}
function tokenButton(t,asPlayer=false){const b=el('button',tokenText(t,asPlayer),'token');b.dataset.token=t;b.onpointerenter=b.onfocus=()=>setHighlight(t);b.onpointerleave=()=>{if(document.activeElement!==b)setHighlight(null);};b.onblur=()=>setHighlight(null);return b;}
// The detail lists rule skeletons one per line; one-line places join them with " / " (groupName).
// owner: the variant whose record the tokens are read from, for the "(the player)" note.
function tokenList(tokens,more=0,owner=null){const ul=el('ul',undefined,'tokens');for(const t of tokens){const li=el('li');li.append(tokenButton(t,!!owner?.playerTokens.has(t)));ul.append(li);}if(more)ul.append(el('li',`+${more} more`,'more'));return ul;}
function similarityBar(entry){
 const parts=similarityParts(entry,atlas.manifest.weights),bar=el('div',undefined,'simbar');
 const top=[...parts].filter(p=>p.shared>0).sort((a,b)=>b.share*b.shared-a.share*a.shared).slice(0,3).map(p=>CATEGORY_NAMES[p.category]);
 bar.setAttribute('role','img');bar.setAttribute('aria-label','Shared most in: '+(top.join(', ')||'nothing'));
 for(const p of parts){const seg=el('span');seg.style.flexGrow=p.share;seg.title=`${CATEGORY_NAMES[p.category]}: ${Math.round(p.shared*100)}% shared`;const fill=el('i');fill.style.width=(p.shared*100)+'%';seg.append(fill);bar.append(seg);}
 const wrap=el('div',undefined,'simwrap');wrap.append(bar,el('small','Shared most in: '+(top.join(', ')||'nothing')));return wrap;
}
// A group card: the detail shows why the group holds together; non-members are dimmed on the map.
function openGroup(g){
 if(!isVariantView(view))return;finishProjection();stopCamera();closeCompare(false);closePick();rememberExploration();
 selected=null;setHighlight(null);focusGroup={group:g,set:new Set(g.members)};const level=clusterLevels.find(l=>l.id===g.level),rep=g.rep;
 $('detail').hidden=false;$('detail-group').textContent='MECHANICS · GROUP';$('detail-title').textContent=groupName(g,3);
 $('detail-date').textContent=`${g.size_games} games · ${g.size_variants} variants · Image: ${rep.title} (representative)`;$('detail-color').hidden=true;fillCommon(rep,rep.image_url,rep.work);
 // The link would belong to one member, not the group: reach it through the representative's own detail.
 markOutsideCatalog(rep);$('out').hidden=true;$('link-note').hidden=true;$('detail-image').alt=`${rep.title} — screenshot of the group's representative`;
 const mech=$('mech');mech.hidden=false;mech.replaceChildren();document.body.classList.add('detail-open');$('detail').classList.add('mech');
 mech.append(el('p','Generated from the original distances of the main rules. The name lists rule skeletons that most members share; it is not a genre or the author’s classification.','mech-note'));
 mech.append(el('p',`Stable: kept at least ${Math.round(g.stability.min_jaccard*100)}% of its members when the cut or a category weight changed.`,'mech-note'));
 const share=r=>`${Math.round(r.share_in*100)}% of members · ${Math.round(r.share_out*100)}% elsewhere`;
 const rows=(title,items,open)=>{if(!items.length)return;const d=el('details');d.open=open;d.append(el('summary',`${title} (${items.length})`));const ul=el('ul',undefined,'plain');for(const r of items){const li=el('li');li.append(tokenButton(r.token,r.player_entity_share>=.5),el('small',' '+share(r)));ul.append(li);}d.append(ul);mech.append(d);};
 mech.append(el('h2','Why it holds together'));rows('Distinctive',g.name_tokens,true);rows('Shared by all',g.common_tokens,false);rows('Split within the group',g.split_tokens,false);
 mech.append(el('h2','Representative'));mech.append(variantButton(rep));
 const near=g.boundary.filter(b=>groupById.has(b.nearest_other_group));
 if(near.length){mech.append(el('h2','Near another group'),el('p','On average closer to another shown group than to this one.','mech-note'));const ul=el('ul',undefined,'plain');for(const b of near){const li=el('li'),other=groupById.get(b.nearest_other_group);li.append(variantButton(variantById.get(b.variant_id)));const to=el('button','→ '+groupName(other),'near');to.onclick=()=>openGroup(other);li.append(to);ul.append(li);}mech.append(ul);}
 // Enclosing and enclosed groups, skipping a level where the same members repeat (no level names; author, 2026-10-24).
 const same=x=>x&&x.members.length===g.members.length;let up=groupById.get(g.parent);while(same(up))up=groupById.get(up.parent);
 const related=[...(up?[[up,'Larger']]:[]),...g.children.map(id=>groupById.get(id)).filter(x=>x&&!same(x)).map(x=>[x,'Smaller'])];
 if(related.length){mech.append(el('h2','Larger and smaller groups'));const row=el('ul',undefined,'plain');for(const [x,label]of related){const li=el('li'),b=el('button',groupName(x),'near');b.append(el('small',`${label} · ${x.size_games} games`));b.onclick=()=>openGroup(x);li.append(b);row.append(li);}mech.append(row);}
 mech.append(el('h2',`Members (${g.size_variants})`));const ul=el('ul',undefined,'plain');for(const p of g.points){const li=el('li');li.append(variantButton(p));ul.append(li);}mech.append(ul);
 history.replaceState(null,'','#view='+view+'&group='+g.id);$('hint').hidden=true;$('detail').scrollTop=0;$('close').focus({preventScroll:true});
 showMembers(g.points.filter(placed));redraw();
}
// Bring every member into the part of the map the detail panel leaves free (right panel on desktop, bottom
// sheet on narrow screens), zoomed in as far as they all fit.
function showMembers(pts){
 if(!pts.length)return;const r=canvas.getBoundingClientRect(),d=$('detail').getBoundingClientRect();
 const area={x:0,y:0,w:width,h:height-90};
 if(d.width&&d.left>r.left+r.width*.4)area.w=Math.max(160,d.left-r.left-16);else if(d.height&&d.top>r.top+80&&d.top<r.bottom)area.h=Math.max(120,d.top-r.top-16);
 const xs=pts.map(p=>p.x+tile/2),ys=pts.map(p=>p.y+tile/2),x0=Math.min(...xs),x1=Math.max(...xs),y0=Math.min(...ys),y1=Math.max(...ys);
 const sx=v=>v*scale+tx,sy=v=>v*scale+ty,margin=30;
 const inside=sx(x0)>=area.x+margin&&sx(x1)<=area.x+area.w-margin&&sy(y0)>=area.y+margin&&sy(y1)<=area.y+area.h-margin;
 const next=Math.max(.07,Math.min(2.5,(area.w-2*margin-60)/Math.max(1,x1-x0),(area.h-2*margin-60)/Math.max(1,y1-y0)));
 // Stay only when everyone is visible and fitting would barely zoom in (a wide span can still be tiny points).
 if(inside&&next<=scale*1.15)return;
 moveCamera({scale:next,tx:area.x+area.w/2-(x0+x1)/2*next,ty:area.y+area.h/2-(y0+y1)/2*next});
}
let compareReturn=null;
async function openCompare(a,b){
 compareReturn={index:[...document.querySelectorAll('#mech .compare')].indexOf(document.activeElement),scroll:$('detail').scrollTop};compare={a,b};const mech=$('mech');mech.replaceChildren(el('p','Loading…'));
 let f;try{f=await atlas.features();}catch(e){mech.replaceChildren(el('p','Could not load features: '+e.message));return;}
 if(compare?.a!==a||compare?.b!==b)return;
 mech.replaceChildren();const back=el('button','← Back','back');back.onclick=()=>closeCompare(true);mech.append(back,el('h2',`Compare: ${a.title} ↔ ${b.title}`));
 mech.append(el('p','Shared items are common rule skeletons; conditions, amounts and order are not compared. Every category below is confirmed for both variants, so a one-sided item is a confirmed difference, not an unknown.','mech-note'));
 for(const c of CATEGORIES){const A=new Set(Object.keys(f[a.id].categories[c])),B=new Set(Object.keys(f[b.id].categories[c]));const sec=el('div',undefined,'cat');sec.append(el('h3',CATEGORY_NAMES[c]));
  if(!A.size&&!B.size){sec.append(el('p','Neither (confirmed absent for both)'));mech.append(sec);continue;}
  for(const [label,items,owner]of [['Shared',[...A].filter(t=>B.has(t)),a],[a.title+' only',[...A].filter(t=>!B.has(t)),a],[b.title+' only',[...B].filter(t=>!A.has(t)),b]])if(items.length){const d=el('div');d.append(el('b',label),tokenList(items,0,owner));sec.append(d);}
  mech.append(sec);}
 back.focus({preventScroll:true});
}
function closeCompare(restore){
 if(!compare)return;const a=compare.a;compare=null;
 if(restore&&selected===a){renderMechanics(a);$('detail').scrollTop=compareReturn?.scroll||0;const again=document.querySelectorAll('#mech .compare')[compareReturn?.index];(again||$('close')).focus({preventScroll:true});}
 compareReturn=null;
}
function closePick(){$('pick').hidden=true;}
function showPick(found,x,y){const pick=$('pick');pick.replaceChildren(el('p','Overlapping points'));for(const {w}of found.slice(0,12)){const b=el('button',w.title);if(w.kind==='variant')b.append(el('small',w.platform));b.onclick=()=>{closePick();go(w);};pick.append(b);}pick.style.left=Math.min(width-230,x+8)+'px';pick.style.top=Math.min(height-40,y+8)+'px';pick.hidden=false;pick.querySelector('button').focus();}
function closeDetail(){
 finishProjection();stopCamera();closeCompare(false);selected=null;focusGroup=null;setHighlight(null);$('detail').hidden=true;document.body.classList.remove('detail-open');$('mech').hidden=true;history.replaceState(null,'',location.pathname+location.search);
 const saved=exploration;exploration=null;if(!saved){redraw();return;}
 let target=null;
 if(saved.view===view&&saved.width===width&&saved.height===height)target={scale:saved.scale,tx:saved.tx,ty:saved.ty};
 else{const anchor=counterpart(saved.anchor,view);if(anchor&&placed(anchor)){const s=isVariantView(saved.view)===isVariantView(view)?saved.scale:scale;target={scale:s,tx:saved.screenX*width-(anchor.x+tile/2)*s,ty:saved.screenY*height-(anchor.y+tile/2)*s};}}
 // Back to the Find panel the work was chosen from, at the same scroll position and row.
 if(saved.panel){openPanel(false);$('results').scrollTop=saved.scrollTop;const row=$('results').children[saved.focusIndex];if(row)row.focus({preventScroll:true});}
 if(target)moveCamera(target);redraw();
}
function go(w){
 finishProjection();stopCamera();rememberExploration();closePick();
 if(w.kind!=='variant'&&isVariantView(view)){closePanel();const c=counterpart(w,view),ids=coverage[w.id]?.variant_ids||[];if(!c||(ids.length>1&&!chosenVariant.has(w.id))){showWorkInMechanics(w);return;}w=c;}
 if(w.kind==='variant'&&!isVariantView(view)){w=w.work;if(!w)return;}
 select(w);closePanel();
 if(!placed(w))return;
 const next=Math.max(3,scale);moveCamera({scale:next,tx:width*(width<600?.5:.35)-(w.x+tile/2)*next,ty:height*(width<600?.25:.4)-(w.y+tile/2)*next});
}

function setStatusDefault(){
 const rows=visibleWorks();
 if(isVariantView(view)){const shown=variants.filter(placed).length,games=new Set(variants.map(v=>v.game)).size;statusDefault=`${rows.length===shown?'':rows.length+' match · '}Mechanics mapped: ${shown} / ${variants.length} variants · ${games} games`;}
 else statusDefault=`${rows.length} / ${works.length} entries · Catalog ${snapshotDate.replaceAll('-','.')}`;
}
// The Find panel is the only list (author 2026-11-05: the List view was merged into it). With no query it lists
// every work of the current view; in Mechanics, catalog entries outside the survey follow the variants, and the
// rows can be sorted by a measure (highest first; unknown last; ties by title), each row then showing its value.
function panelRows(){
 if(!isVariantView(view))return visibleWorks();
 const outside=works.filter(w=>filtered(w)&&coverage[w.id]?.status!=='compared');let rows=visibleWorks();
 if(listSort!=='default'){const val=w=>w.axes?.[listSort]?.value??null;rows=[...rows].sort((a,b)=>(val(b)??-Infinity)-(val(a)??-Infinity)||a.title.localeCompare(b.title));}
 return [...rows,...outside];
}
function updateSearch(){setStatusDefault();updateStatus();renderResults();redraw();}
function renderResults(){
 const rows=panelRows(),sorted=isVariantView(view)&&listSort!=='default',fragment=document.createDocumentFragment();
 $('sort-pick').hidden=!isVariantView(view);
 for(const w of rows){const b=document.createElement('button');b.append(el('span',w.title));const sm=document.createElement('small');
  sm.textContent=w.kind==='variant'?`${w.platform} · ${w.targetText}`:(names[w.platform_name]||w.platform_name)+(isVariantView(view)?' · not in Mechanics':'');b.append(sm);
  if(sorted&&w.kind==='variant'){const a=w.axes?.[listSort];b.append(el('small',`${atlas.layouts.axes[listSort].label}: ${a?.value===null||a?.value===undefined?'unknown':formatAxisValue(listSort,a.value)}`,'measure'));}
  b.onclick=()=>go(w);b.onfocus=()=>{hoverPoint=null;hover=w;updateStatus();};b.onblur=clearHover;
  b.onpointerenter=e=>{if(!scrolledUnder(e)){hoverPoint=null;hover=w;updateStatus();}};b.onpointermove=()=>{if(pointerMoved&&hover!==w){hoverPoint=null;hover=w;updateStatus();}};b.onpointerleave=e=>{if(!scrolledUnder(e))clearHover();};
  fragment.append(b);}
 $('results').replaceChildren(fragment);if(!rows.length)$('results').textContent='No matching works.';
 const nv=rows.filter(w=>w.kind==='variant').length,plural=(n,w)=>`${n} ${w}${n===1?'':'s'}`;
 $('results-count').textContent=(isVariantView(view)?`${plural(nv,'variant')} · ${plural(rows.length-nv,'entry')} not in Mechanics`.replace('entrys','entries'):plural(rows.length,'work'))+(sorted?' · by '+atlas.layouts.axes[listSort].label+', highest first':'');
}
function openPanel(focusQuery=true){$('search-panel').hidden=false;$('search-open').setAttribute('aria-expanded','true');if(focusQuery)$('query').focus();}
function closePanel(){$('search-panel').hidden=true;$('search-open').setAttribute('aria-expanded','false');}
// Keyboard focus scrolls the results under a resting mouse; the browser then reports the pointer entering and leaving
// items although it never moved. Those events must not replace the focused work in the (announced) status.
let lastPointer=null,pointerMoved=false;document.addEventListener('pointermove',e=>{pointerMoved=!lastPointer||e.clientX!==lastPointer.x||e.clientY!==lastPointer.y;lastPointer={x:e.clientX,y:e.clientY};},true);
function scrolledUnder(e){return !!lastPointer&&e.clientX===lastPointer.x&&e.clientY===lastPointer.y&&!!document.activeElement?.closest?.('#results');}

// Commit hashes and artifact digests are shortened for display; the record keeps the full value.
function shortVersion(v){if(!v)return '';const s=String(v).replace(/^sha256:/,'');return /^[0-9a-f]{12,}$/i.test(s)?s.slice(0,7):s;}
// Mechanics data arrives on first use; positions, distances and neighbors come from one checked set.
function setupAtlas(data){
 atlas=data;coverage=data.variants.catalog_coverage;const byWork=new Map(works.map(w=>[w.id,w]));
 const coords=Object.entries(data.layouts.variants).filter(([,p])=>p.mechanics.projection_status==='projected');
 const xs=coords.map(([,p])=>p.mechanics.x),ys=coords.map(([,p])=>p.mechanics.y);
 let gaps=coords.map(([,a])=>Math.min(...coords.filter(([,b])=>b!==a).map(([,b])=>Math.hypot(a.mechanics.x-b.mechanics.x,a.mechanics.y-b.mechanics.y)))).sort((a,b)=>a-b);
 const unit=42/Math.max(1e-6,gaps[Math.floor(gaps.length/2)]),minX=Math.min(...xs),minY=Math.min(...ys);
 variants=data.variants.variants.map(r=>{const layout=data.layouts.variants[r.variant_id],work=r.catalog_work_ids.map(id=>byWork.get(id)).find(Boolean)||null;const t=r.target;const m=layout.mechanics;
  const years=r.catalog_work_ids.map(id=>byWork.get(id)?.chronology?.date_start).filter(Boolean).map(d=>+d.slice(0,4));
  return {kind:'variant',id:r.variant_id,hash:r.catalog_work_ids[0]||'00',game:r.game_id,title:r.title||r.game_id,work,workIds:r.catalog_work_ids,platform:variantPlatform(t.platform),targetText:[t.platform,shortVersion(t.version||t.revision),t.mode].filter(Boolean).join(' '),
   chronology:work?.chronology,year:years.length?Math.min(...years):null,image_url:work?.image_url,link_url:work?.link_url||'undefined',link_type:work?.link_type,starColor:work?.starColor,
   inputFamily:r.input_family,authorOnly:r.author_statement_only,playerTokens:new Set(r.player_entity_tokens||[]),sourceUrls:r.source_urls||[],mapped:m.projection_status==='projected',
   mechX:m.x===null?0:(m.x-minX)*unit-14.5,mechY:m.y===null?0:(m.y-minY)*unit-14.5,axes:layout.axes,x:0,y:0};});
 // Discrete input splits by Signal variety (author 2026-11-05).
 for(const v of variants)if(v.inputFamily==='Discrete'){const n=v.axes.signal_variety?.value;v.inputFamily=n===1?'Discrete, one kind':n>1?'Discrete, several kinds':'Discrete';}
 for(const id of MEASURE_COLORS){const r=data.layouts.axis_ranges?.[id];if(!r||!data.layouts.axes[id])throw Error('Measure definitions are missing');measureRange[id]={lo:r.min,hi:r.max};}
 variantById=new Map(variants.map(v=>[v.id,v]));for(const v of variants)v.groups={};
 // Only stable groups are shown or selectable (author, 2026-10-23); unstable ones stay in clusters.json for the record.
 clusterLevels=(data.clusters?.levels||[]).map(level=>({id:level.id,height:level.height,clusters:level.clusters.filter(c=>c.stability.stable).map((c,i)=>({...c,level:level.id,color:groupColor(i),points:c.members.map(id=>variantById.get(id)),rep:variantById.get(c.representative)}))}));
 for(const level of clusterLevels)for(const c of level.clusters){groupById.set(c.id,c);for(const p of c.points)p.groups[level.id]=c;}
 const mx=variants.filter(v=>v.mapped).map(v=>v.mechX),my=variants.filter(v=>v.mapped).map(v=>v.mechY);
 mechBounds={x:Math.min(...mx)-120,y:Math.min(...my)-120,w:Math.max(...mx)-Math.min(...mx)+269,h:Math.max(...my)-Math.min(...my)+269};
 for(const w of works){const fam=new Set((coverage[w.id]?.variant_ids||[]).map(id=>variants.find(v=>v.id===id)?.inputFamily));w.inputFamily=!fam.size?'Not compared':fam.size>1?'Mixed':[...fam][0];}
 // A catalog entry takes its variants' measure when they agree; otherwise "variants differ".
 for(const w of works){w.measures={};const vs=(coverage[w.id]?.variant_ids||[]).map(id=>variantById.get(id)).filter(Boolean);
  for(const id of MEASURE_COLORS){const vals=new Set(vs.map(v=>v.axes[id]?.value??null));w.measures[id]=!vs.length?null:vals.size>1?MIXED:[...vals][0];}}
 const sort=$('list-sort');for(const [id,meta]of Object.entries(data.layouts.axes)){const o=document.createElement('option');o.value=id;o.textContent=meta.label;sort.append(o);}
}

canvas.addEventListener('wheel',e=>{e.preventDefault();const r=canvas.getBoundingClientRect();zoom(Math.exp(-e.deltaY*.0015),e.clientX-r.left,e.clientY-r.top);$('hint').hidden=true;},{passive:false});
canvas.addEventListener('pointerdown',e=>{clearHover();stopCamera();closePick();canvas.setPointerCapture(e.pointerId);pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});gesture=null;moved=false;});
canvas.addEventListener('pointermove',e=>{const r=canvas.getBoundingClientRect();if(!pointers.has(e.pointerId)){hoverPoint={x:e.clientX-r.left,y:e.clientY-r.top};hover=hit(hoverPoint.x,hoverPoint.y);hoverGroup=hover?null:groupAt(hoverPoint.x,hoverPoint.y);canvas.style.cursor=hover||hoverGroup?'pointer':'grab';updateStatus();redraw();return;}const prev=pointers.get(e.pointerId);pointers.set(e.pointerId,{x:e.clientX,y:e.clientY});if(pointers.size===1){const dx=e.clientX-prev.x,dy=e.clientY-prev.y;tx+=dx;ty+=dy;if(Math.abs(dx)+Math.abs(dy)>2)moved=true;}else{const [a,b]=[...pointers.values()];const dist=Math.hypot(a.x-b.x,a.y-b.y),cx=(a.x+b.x)/2-r.left,cy=(a.y+b.y)/2-r.top;if(gesture){zoom(dist/gesture.dist,cx,cy);tx+=cx-gesture.cx;ty+=cy-gesture.cy;}gesture={dist,cx,cy};moved=true;}$('hint').hidden=true;redraw();});
canvas.addEventListener('pointerup',e=>{const r=canvas.getBoundingClientRect(),x=e.clientX-r.left,y=e.clientY-r.top;if(!moved&&pointers.size===1){const found=hitAll(x,y);
 // Points drawn on top of each other get a candidate list instead of picking the topmost.
 const close=found.filter(f=>f.d-found[0]?.d<4);if(close.length>1)showPick(close,x,y);else if(found.length)go(found[0].w);
 // A press on a shaded area away from any point opens that group.
 else{const g=groupAt(x,y);if(g)openGroup(g);}}pointers.delete(e.pointerId);gesture=null;});
canvas.addEventListener('pointercancel',e=>{pointers.delete(e.pointerId);gesture=null;clearHover();});
canvas.addEventListener('pointerleave',clearHover);
$('search-open').onclick=()=>{if($('search-panel').hidden)openPanel();else closePanel();};$('query').oninput=updateSearch;$('play-only').onchange=updateSearch;$('categories').onclick=()=>switchView('star');$('projection').onclick=()=>switchView('timeline');$('mechanics').onclick=()=>switchView('mechanics');$('close').onclick=closeDetail;$('home').onclick=home;$('plus').onclick=()=>zoom(1.4);$('minus').onclick=()=>zoom(1/1.4);$('about-open').onclick=()=>$('about').showModal();
async function setColorMode(next){
 // Measure colors come with the Mechanics data; load it on demand from Categories / Timeline.
 if(MEASURE_COLORS.includes(next)&&!await ensureAtlas()){$('color-mode').value=colorMode;return;}
 colorMode=next;$('color-mode').value=next;updateLegend();redraw();
}
$('color-mode').onchange=()=>setColorMode($('color-mode').value);
$('list-sort').onchange=()=>{listSort=$('list-sort').value;renderResults();$('results').scrollTop=0;};
// Links to the current view. An open detail is linked by its ID, since regenerating the Atlas moves the positions in
// Mechanics; the camera (center x, center y, scale) is written only when nothing is open and the map is not at "All".
function viewLink(){
 finishProjection();const params=new URLSearchParams({view});
 if($('color-mode').value!=='image')params.set('color',$('color-mode').value);
 if($('query').value.trim())params.set('q',$('query').value.trim());
 if($('play-only').checked)params.set('play','1');
 if(!$('detail').hidden){
  const shown=new URLSearchParams(location.hash.slice(1));
  if(focusGroup)params.set('group',focusGroup.group.id);
  else if(selected)params.set(selected.kind==='variant'?'variant':'work',selected.id);
  else if(shown.get('work'))params.set('work',shown.get('work'));
 }else{
  const now=cameraMotion?.to||{scale,tx,ty},all=fitTarget(mapBounds);
  if(Math.abs(now.scale/all.scale-1)>1e-3||Math.hypot(now.tx-all.tx,now.ty-all.ty)>1)
   params.set('at',[((width/2-now.tx)/now.scale).toFixed(1),((height/2-now.ty)/now.scale).toFixed(1),+now.scale.toPrecision(4)].join());
 }
 const url=new URL(location.href);url.hash=params.toString().replaceAll('%2C',',');return url.href;
}
async function openLink(hash){
 const params=new URLSearchParams(hash.slice(1));
 // Links made while the Axes view existed open in Mechanics; links to a work from before the views were recorded in Categories.
 const asked=params.get('view')==='axes'?'mechanics':params.get('view'),next=Object.hasOwn(viewName,asked)?asked:'star';
 $('query').value=params.get('q')||'';$('play-only').checked=params.get('play')==='1';updateSearch();
 const color=params.get('color');await setColorMode([...$('color-mode').options].some(o=>o.value===color)?color:'image');
 await switchView(next);
 const v=isVariantView(view)&&variantById.get(params.get('variant')),w=works.find(w=>w.id===params.get('work')),g=isVariantView(view)&&groupById.get(params.get('group'));
 if(v)return go(v);if(w)return go(w);if(g)return openGroup(g);
 crossFade=null;home();
 const at=(params.get('at')||'').split(',').map(Number);
 if(view===next&&at.length===3&&at.every(Number.isFinite)&&at[2]>0){
  scale=Math.max(sideMode?.025:.07,Math.min(6,at[2]));tx=width/2-at[0]*scale;ty=height/2-at[1]*scale;$('hint').hidden=true;redraw();
 }
}
let copiedTimer=0;
function hideLinkBox(){$('link-box').hidden=true;}
async function copyLink(){
 const url=viewLink(),button=$('copy-link');hideLinkBox();clearTimeout(copiedTimer);button.classList.remove('copied');$('copy-label').textContent='Copy link';$('copy-status').textContent='';
 try{await navigator.clipboard.writeText(url);}
 // No clipboard (not a secure context, or permission denied): offer the link for copying by hand.
 catch{$('link-box').hidden=false;$('link-url').value=url;$('link-url').focus();$('link-url').select();return;}
 button.classList.add('copied');$('copy-label').textContent='Copied';$('copy-status').textContent='Link copied';
 copiedTimer=setTimeout(()=>{button.classList.remove('copied');$('copy-label').textContent='Copy link';$('copy-status').textContent='';},1500);
}
$('copy-link').onclick=copyLink;$('link-url').onblur=hideLinkBox;
document.addEventListener('keydown',e=>{
 if(e.defaultPrevented||e.isComposing||e.ctrlKey||e.metaKey||e.altKey||$('about').open)return;
 if(e.key==='Escape'){
  if(!$('link-box').hidden){hideLinkBox();$('copy-link').focus();return;}
  if(!$('pick').hidden){closePick();canvas.focus?.();}
  else if(compare)closeCompare(true);
  else if(!$('search-panel').hidden){closePanel();$('search-open').focus();}
  else if(!$('detail').hidden){const back=!!exploration?.panel;closeDetail();if(!back)$('search-open').focus();}
  return;
 }
 if(e.target.closest('input,textarea,select,[contenteditable]:not([contenteditable="false"]),[role="textbox"]')||!works.length)return;
 const key=e.key.toLowerCase();
 if(key==='/'||key==='f'){e.preventDefault();openPanel();return;}
 if(key==='l'){e.preventDefault();if(!e.repeat)copyLink();return;}
 const viewKeys={c:'star',t:'timeline',m:'mechanics'};
 if(viewKeys[key]){e.preventDefault();switchView(viewKeys[key]);return;}
 if(key==='?'){e.preventDefault();$('about').showModal();return;}
 if(key==='+'||key==='='||e.code==='NumpadAdd'){e.preventDefault();zoom(1.4);}
 else if(key==='-'||key==='_'||e.code==='NumpadSubtract'){e.preventDefault();zoom(1/1.4);}
 else if(key==='0'||key==='home'){e.preventDefault();home();}
 else if(['arrowleft','arrowright','arrowup','arrowdown'].includes(key)){
  e.preventDefault();stopCamera();const step=e.shiftKey?200:80;
  if(key==='arrowleft')tx+=step;if(key==='arrowright')tx-=step;
  if(key==='arrowup')ty+=step;if(key==='arrowdown')ty-=step;
  $('hint').hidden=true;redraw();
 }
});window.addEventListener('resize',resize);
try{const response=await fetch('data/works.json');if(!response.ok)throw Error('Could not load the catalog');const catalog=await response.json();works=catalog.works;snapshotDate=catalog.snapshot;$('catalog-summary').textContent=`${works.length} games and tools · ${snapshotDate}. `;let palette={};try{const colors=await(await fetch('data/colors.json')).json();if(colors.catalog_sha256===catalog.sha256)palette=colors.colors;}catch{}for(const w of works){const c=palette[w.id];w.kind='work';w.starColor=c?.source_url===w.image_url?c.color:'#6c7883';w.colorStatus=c?.source_url===w.image_url?c.status:'unavailable';w.year=w.chronology?.date_start?+w.chronology.date_start.slice(0,4):null;w.inputFamily='Not compared';}
 const years=works.map(w=>w.year).filter(Boolean);if(years.length)yearRange={first:Math.min(...years),last:Math.max(...years)};
 const grouped=Map.groupBy?Map.groupBy(works,w=>w.platform_name):works.reduce((m,w)=>(m.has(w.platform_name)||m.set(w.platform_name,[]),m.get(w.platform_name).push(w),m),new Map());for(const [key,items]of grouped){const extraIndex=groups.filter(g=>g.extra).length;const [cx,cy]=centers[key]||[1950+(extraIndex%3)*400,-950+Math.floor(extraIndex/3)*400];const layout=cloud(items,cx,cy);const b=document.createElement('button');b.className='region'+(items.length<20?' small':'');b.title=(names[key]||key)+' / '+items.length+' entries';b.setAttribute('aria-label','Zoom to '+b.title);b.textContent=names[key]||key;const count=document.createElement('span');count.textContent=items.length;b.append(count);const g={...layout,key,original:{...layout},button:b,small:items.length<20,extra:!centers[key]};b.onclick=()=>{finishProjection();fit({x:g.x-55,y:g.y-70,w:g.w+110,h:g.h+140},true);$('hint').hidden=true;};groups.push(g);$('regions').append(b);const textRange=document.createRange();textRange.selectNodeContents(b);g.textWidth=Math.max(42,Math.ceil(textRange.getBoundingClientRect().width)+12);textRange.detach();}
 workColors={catalog:platformColors([...grouped.keys()]),variant:platformColors(VARIANT_PLATFORMS)};
 const left=Math.min(...groups.map(g=>g.x))-140,top=Math.min(...groups.map(g=>g.y))-130,right=Math.max(...groups.map(g=>g.x+g.w))+140,bottom=Math.max(...groups.map(g=>g.y+g.h))+100;mapBounds={x:left,y:top,w:right-left,h:bottom-top};
 starBounds={...mapBounds};for(const w of works){w.mapX=w.x;w.mapY=w.y;}const sideOrder=[...grouped.keys()].sort((a,b)=>{const mean=key=>grouped.get(key).reduce((sum,w)=>sum+w.mapY+tile/2,0)/grouped.get(key).length;return mean(a)-mean(b)||a.localeCompare(b);});timeLayout=sideLayout(works,sideOrder);for(const w of works){w.sideX=w.x;w.sideY=w.y;w.x=w.mapX;w.y=w.mapY;}for(const g of groups)g.side=timeLayout.lanes.find(l=>l.key===g.key);
 resize();home();updateViewControls();updateSearch();
 if(location.hash.length>1)await openLink(location.hash);
 // A link pasted into a tab that already shows the map changes only the hash (replaceState does not fire this).
 window.addEventListener('hashchange',()=>{const hash=location.hash;exploration=null;closePanel();if(!$('detail').hidden){closeDetail();history.replaceState(null,'',hash||location.pathname+location.search);}openLink(hash);});
 window.starMap={get transitioning(){return !!transition||!!cameraMotion||!!crossFade;},get crossSummary(){return crossSummary;},get crossing(){return !!crossFade;},get anchorId(){return transition?.anchor.id;},get sideMode(){return sideMode;},get view(){return view;},get dates(){return works.map(w=>({id:w.id,...w.chronology}));},get count(){return works.length;},get scale(){return scale;},get camera(){return {x:tx,y:ty};},get positions(){return works.map(w=>({id:w.id,x:w.x,y:w.y,group:w.platform_name}));},get variantPositions(){return variants.map(v=>({id:v.id,game:v.game,x:v.x,y:v.y,placed:placed(v)}));},get selectedId(){return selected?.id||null;},get colorMode(){return colorMode;},get atlasReady(){return !!atlas;},get atlasHashChecked(){return atlas?.hashChecked;},get groupLevel(){return view==='mechanics'?shownLevel?.id||null:null;},get groupLabels(){return [...groupButtons.entries()].filter(([,b])=>!b.hidden).map(([id])=>id);},get focusGroupId(){return focusGroup?.group.id||null;},get hoverGroupId(){return hoverGroup?.id||null;},groupAt(x,y){return groupAt(x,y)?.id||null;},hitAt(x,y){return hit(x,y)?.id||null;},get highlightCount(){return highlight?.ids.size??null;},get listSort(){return listSort;},
  screenOf(id){const p=points().find(p=>p.id===id);return p?{x:(p.x+tile/2)*scale+tx,y:(p.y+tile/2)*scale+ty}:null;},get colorStates(){return works.reduce((a,w)=>(a[w.colorStatus]=(a[w.colorStatus]||0)+1,a),{});},get imageStates(){return [...images.values()].reduce((a,v)=>(a[v.state]=(a[v.state]||0)+1,a),{});}};
}catch(error){$('count').textContent='Loading failed';$('hint').textContent=error.message+'. Open this page through an HTTP server.';}
