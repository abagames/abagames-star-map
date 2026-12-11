const fs=require('node:fs/promises'),path=require('node:path'),crypto=require('node:crypto');
const {execFile}=require('node:child_process');const {promisify}=require('node:util');const run=promisify(execFile);
const {chromium}=require(process.env.STAR_MAP_PLAYWRIGHT||'playwright');
const root=path.resolve(__dirname,'..'),cache=process.env.STAR_MAP_IMAGE_CACHE||'/tmp/aba-star-map-image-cache';
(async()=>{
 await fs.mkdir(cache,{recursive:true});const data=JSON.parse(await fs.readFile(path.join(root,'docs/data/works.json'),'utf8'));
 let colors={};try{const prev=JSON.parse(await fs.readFile(path.join(root,'docs/data/colors.json'),'utf8'));if(prev.method==='hue-mode-v1'&&!process.argv.includes('--refresh'))colors=prev.colors;}catch{}
 const currentIds=new Set(data.works.map(w=>w.id));for(const id of Object.keys(colors))if(!currentIds.has(id))delete colors[id];
 const browser=await chromium.launch({headless:true});let cursor=0,finished=0;
 async function worker(){const page=await browser.newPage();await page.goto(process.env.STAR_MAP_URL||'http://127.0.0.1:8765/');
 while(cursor<data.works.length){const w=data.works[cursor++];if(colors[w.id]?.source_url===w.image_url&&!(process.argv.includes('--retry-unavailable')&&colors[w.id].status==='unavailable'&&w.image_url!=='undefined')){finished++;continue;}
 const record={source_url:w.image_url,color:'#6c7883',status:'unavailable',raw:null};
 if(w.image_url==='undefined')record.reason='image-url-unset';else try{
 const file=path.join(cache,crypto.createHash('sha256').update(w.image_url).digest('hex'));
 try{if(process.argv.includes('--refresh'))throw Error('refresh');await fs.access(file);}catch{
 // GitHub's /raw/ URL has an equivalent raw-content host; retain both URLs.
 let url=w.image_url.trim();if(url.startsWith('https://github.com/')&&url.includes('/raw/'))url=url.replace('https://github.com/','https://raw.githubusercontent.com/').replace('/raw/','/');
 record.fetched_url=url;await run('curl',['-f','-sS','-L','--connect-timeout','5','--max-time','15','--max-filesize','10000000',url,'-o',file],{maxBuffer:1024*1024});}
 const bytes=await fs.readFile(file);record.sha256=crypto.createHash('sha256').update(bytes).digest('hex');
 const result=await page.evaluate(async base64=>{const {representativeColor}=await import('./colors.js');const blob=await (await fetch('data:application/octet-stream;base64,'+base64)).blob();const bitmap=await createImageBitmap(blob);const canvas=document.createElement('canvas');canvas.width=canvas.height=64;const c=canvas.getContext('2d');c.imageSmoothingEnabled=false;c.drawImage(bitmap,0,0,64,64);bitmap.close();return representativeColor(c.getImageData(0,0,64,64).data);},bytes.toString('base64'));Object.assign(record,result);
 }catch(e){record.reason=(e.stderr||e.message).trim().slice(0,220);}
 colors[w.id]=record;finished++;if(finished%40===0){console.log(`${finished}/${data.works.length}`);}
 }await page.close();}
 async function save(){await fs.writeFile(path.join(root,'docs/data/colors.json.tmp'),JSON.stringify({method:'hue-mode-v1',generated:new Date().toISOString().slice(0,10),catalog_sha256:data.sha256,colors},null,2)+'\n');await fs.rename(path.join(root,'docs/data/colors.json.tmp'),path.join(root,'docs/data/colors.json'));}
 await Promise.all(Array.from({length:8},worker));await save();await browser.close();console.log(JSON.stringify(Object.values(colors).reduce((a,c)=>(a[c.status]=(a[c.status]||0)+1,a),{})));
})().catch(e=>{console.error(e);process.exit(1);});
