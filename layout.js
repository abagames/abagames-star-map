// Fixed seed and minimum spacing keep the map stable and selectable.
export function cloud(items,cx,cy){
 let seed=items.reduce((n,w)=>[...w.id].reduce((v,c)=>(Math.imul(v,31)+c.charCodeAt(0))>>>0,n),2166136261);
 const random=()=>{seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed/4294967296;};
 const radius=items.length===1?0:Math.max(75,Math.sqrt(items.length)*36),points=[];
 for(const w of items){let x,y,attempt=0;do{const angle=random()*Math.PI*2,r=radius*Math.pow(random(),.72);x=cx+Math.cos(angle)*r*1.14;y=cy+Math.sin(angle)*r*.78;attempt++;}while(attempt<10000&&points.some(p=>Math.hypot(p.x-x,p.y-y)<47));
  if(attempt>=10000)throw Error('Could not place the star cluster');w.x=x-14.5;w.y=y-14.5;points.push({x,y});
 }
 const minX=Math.min(...items.map(w=>w.x)),minY=Math.min(...items.map(w=>w.y)),maxX=Math.max(...items.map(w=>w.x+29)),maxY=Math.max(...items.map(w=>w.y+29));
 return {x:minX,y:minY,w:Math.max(80,maxX-minX),h:Math.max(80,maxY-minY),labelX:cx,labelY:minY};
}
export const centers={one_button:[0,100],flash:[-820,-570],browser:[850,-520],windows:[-1300,20],palm:[-1070,420],misc:[-940,800],java:[-480,880],piece:[0,970],i_appli:[540,900],wonder_witch:[1000,800],petitcom:[1330,480],pc_98:[1380,80],unity:[1490,-300],pocket_cosmo:[1020,-980],ruputer:[450,-1090],zaurus:[-180,-1140],pc_60:[-760,-1030]};

// The same works viewed along time: year bands, category lanes.
export function sideLayout(works,keys){
 const dated=works.filter(w=>w.chronology?.date_start);
 const first=dated.length?Math.min(...dated.map(w=>+w.chronology.date_start.slice(0,4))):1980,last=dated.length?Math.max(...dated.map(w=>+w.chronology.date_end.slice(0,4))):2026;
 let top=0;const lanes=[];
 for(const key of keys){
  const items=works.filter(w=>w.platform_name===key),bins=new Map();
  for(const w of items){const year=w.chronology?.date_start?.slice(0,4)||'unknown';if(!bins.has(year))bins.set(year,[]);bins.get(year).push(w);}
  const height=Math.max(170,...[...bins.values()].map(a=>Math.ceil(a.length/3)*46+70));
  for(const [year,stars]of bins){stars.sort((a,b)=>a.id.localeCompare(b.id));stars.forEach((w,i)=>{w.x=(year==='unknown'?-160:(+year-first)*150)+(i%3-1)*40;w.y=top+(height-Math.ceil(stars.length/3)*46)/2+Math.floor(i/3)*46;});}
  lanes.push({key,x:-80,y:top,w:(last-first)*150+180,h:height,labelX:0,labelY:items.reduce((sum,w)=>sum+w.y+14.5,0)/items.length});top+=height;
 }
 return {lanes,first,last,bounds:{x:-160,y:-60,w:(last-first)*150+400,h:top+120}};
}

// Resolve only screen-space label collisions; keep the underlying mean fixed.
export function spreadLabels(labels,minY,maxY,gap=36){
 const sorted=labels.map(l=>({...l})).sort((a,b)=>a.y-b.y);
 if(!sorted.length)return sorted;
 for(let i=0;i<sorted.length;i++)sorted[i].displayY=Math.max(sorted[i].y,i?sorted[i-1].displayY+gap:minY);
 sorted[sorted.length-1].displayY=Math.min(maxY,sorted[sorted.length-1].displayY);
 for(let i=sorted.length-2;i>=0;i--)sorted[i].displayY=Math.min(sorted[i].displayY,sorted[i+1].displayY-gap);
 return sorted;
}
