// A saturation-weighted hue mode, sampled from the first decoded image frame.
export function representativeColor(rgba){
 const bins=Array.from({length:24},()=>({weight:0,r:0,g:0,b:0}));let eligible=0;
 for(let i=0;i<rgba.length;i+=4){if(rgba[i+3]<128)continue;const r=rgba[i]/255,g=rgba[i+1]/255,b=rgba[i+2]/255,max=Math.max(r,g,b),min=Math.min(r,g,b),delta=max-min,l=(max+min)/2;
  if(l<.10||l>.92||delta<.08)continue;
  const sat=delta/(1-Math.abs(2*l-1));if(sat<.20)continue;
  let hue=max===r?((g-b)/delta)%6:max===g?(b-r)/delta+2:(r-g)/delta+4;hue=(hue*60+360)%360;
  const bucket=bins[Math.round(hue/15)%24],weight=sat*sat;bucket.weight+=weight;bucket.r+=rgba[i]*weight;bucket.g+=rgba[i+1]*weight;bucket.b+=rgba[i+2]*weight;eligible++;
 }
 const winner=bins.reduce((a,b)=>a.weight>b.weight?a:b);if(eligible<8||!winner.weight)return {status:'monochrome',color:'#c7cbd0',raw:null};
 const rgb=[winner.r,winner.g,winner.b].map(v=>Math.round(v/winner.weight));
 const max=Math.max(...rgb)/255,min=Math.min(...rgb)/255,delta=max-min,l=(max+min)/2;const [r,g,b]=rgb.map(v=>v/255);
 let hue=max===r?((g-b)/delta)%6:max===g?(b-r)/delta+2:(r-g)/delta+4;hue=(hue*60+360)%360;
 const sat=Math.min(.9,Math.max(.48,delta/(1-Math.abs(2*l-1))));
 return {status:'extracted',color:`hsl(${Math.round(hue)} ${Math.round(sat*100)}% ${Math.round(Math.min(.73,Math.max(.59,l))*100)}%)`,raw:'#'+rgb.map(v=>v.toString(16).padStart(2,'0')).join('')};
}
