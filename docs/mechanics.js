// Mechanics data: generated offline (scripts/build-atlas*.py); the browser only reads and checks it.
export const SUPPORTED={format:'atlas-0.1',feature:'stage1-core-sets-v1/tokens-1.2',projection:'umap-precomputed-0.2',clusters:'clusters-0.6'};
export const CATEGORIES=['Input','Actions','Interactions','Role transitions','Resource conversion','Space/Time','Scoring','Progression','Purpose','Mechanic tags'];
export const CATEGORY_NAMES={'Input':'Input','Actions':'Actions','Interactions':'Interactions','Role transitions':'Role changes','Resource conversion':'Resources','Space/Time':'Space & time','Scoring':'Scoring','Progression':'Progression','Purpose':'Purpose','Mechanic tags':'Mechanic tags'};
export const AXIS_IDS=['signal_variety','automation','role_swaps','year','isolation'];
// Per-variant measures (formerly the Axes view, removed by the author 2026-11-05). One short line each, shown
// beside the value in the detail, in the colour legend and in the list sort.
export const AXIS_NOTES={signal_variety:'Kinds of input the game uses (press, hold, point, …).',automation:'Share of actions that happen without input.',role_swaps:'Changes that turn one role into another (e.g. hazard → collectible), not appearing or leaving.',year:'The catalog entry’s first year, estimates included.',isolation:'Distance to the 3 most similar surveyed games. Not novelty.'};

async function sha256(buffer){
 if(!crypto?.subtle)return null;
 return [...new Uint8Array(await crypto.subtle.digest('SHA-256',buffer))].map(b=>b.toString(16).padStart(2,'0')).join('');
}
// Read a generated file and refuse it unless its hash matches the manifest (plan: 生成データの契約).
async function verified(name,manifest){
 const response=await fetch('data/atlas/'+name);if(!response.ok)throw Error(`Could not load ${name}`);
 const buffer=await response.arrayBuffer(),digest=await sha256(buffer);
 if(digest!==null&&digest!==manifest.outputs_sha256[name])throw Error(`${name} does not match its manifest`);
 return JSON.parse(new TextDecoder().decode(buffer));
}
export async function loadAtlas(){
 const response=await fetch('data/atlas/manifest.json');if(!response.ok)throw Error('Mechanics data is not available');
 const manifest=await response.json();
 if(manifest.format_version!==SUPPORTED.format||manifest.feature_version!==SUPPORTED.feature||manifest.projection_version!==SUPPORTED.projection)throw Error('Mechanics data version is not supported by this viewer');
 // Groups are optional: without them the maps still work, only the group layer and card are missing.
 const withClusters=manifest.clusters_version===SUPPORTED.clusters&&!!manifest.outputs_sha256['clusters.json'];
 const [variants,layouts,neighbors,clusters]=await Promise.all(['variants.json','layouts.json','neighbors.json',...(withClusters?['clusters.json']:[])].map(n=>verified(n,manifest)));
 if(layouts.feature_version!==manifest.feature_version||Object.keys(neighbors.variants).some(v=>!layouts.variants[v]))throw Error('Mechanics data files disagree');
 if(clusters&&(clusters.feature_version!==manifest.feature_version||clusters.levels.some(l=>l.clusters.some(c=>c.members.some(v=>!layouts.variants[v])))))throw Error('Mechanics group data disagrees');
 let features=null;
 return {manifest,variants,layouts,neighbors,clusters:clusters||null,hashChecked:!!crypto?.subtle,
  async features(){if(!features)features=verified('features.json',manifest).then(d=>d.variants);return features;}};
}

// Colour modes. Year uses one fixed range for every view; unknown years stay neutral.
export const NEUTRAL='#6c7883';
export function yearColor(year,range){
 if(!year)return NEUTRAL;
 const u=range.last>range.first?(year-range.first)/(range.last-range.first):.5;
 return `hsl(${Math.round(220-u*190)} 70% ${Math.round(58+u*8)}%)`;
}
// Year ramp: blue (old) → orange (new). Measure ramp (Automation, Isolation): a different hue path, violet (low)
// → yellow-green (high), so a measure is not mistaken for a year.
export function rampColor(value,lo,hi){
 if(value===null||value===undefined)return NEUTRAL;
 const u=hi>lo?Math.max(0,Math.min(1,(value-lo)/(hi-lo))):.5;
 return `hsl(${Math.round(275-u*200)} 62% ${Math.round(56+u*10)}%)`;
}
// Discrete input is split by Signal variety (author 2026-11-05): one kind of signal, or several (press + hold, …).
export const INPUT_COLORS={'Discrete, one kind':'#a9d4f5','Discrete, several kinds':'#5c8fe0','Continuous':'#e6a365','Gesture':'#ce91da','Mixed':'#7fd8b0','Automatic only':'#d9d678','Unknown':'#8e99a2','Not compared':'#4c5862'};
const PLATFORM_PALETTE=['#7db9e9','#e6a365','#7fd8b0','#ce91da','#d9d678','#e98b8b','#8ad0d6','#c7a77d','#a3b8f0','#b5d98a','#f0a8c8','#9fd4b8','#d0b0f0','#e0c070','#88b8a8','#c09090','#a0a0d0'];
export function platformColors(keys){return Object.fromEntries(keys.map((k,i)=>[k,i<PLATFORM_PALETTE.length?PLATFORM_PALETTE[i]:NEUTRAL]));}
// Surveyed-version platforms, grouped so the legend stays short; unlisted ones are "Other".
export function variantPlatform(name){
 const p=(name||'').toLowerCase();
 if(!p)return 'Unknown';
 if(p==='browser'||p==='web'||p.startsWith('html'))return 'Browser';
 if(p.includes('flash'))return 'Flash';
 if(p.includes('windows'))return 'Windows';
 if(p.includes('java'))return 'Java';
 if(p.includes('palm'))return 'Palm OS';
 if(p.includes('プチコン')||p.includes('petitcom'))return 'Petitcom';
 return 'Other';
}
export const VARIANT_PLATFORMS=['Browser','Flash','Windows','Java','Palm OS','Petitcom','Other','Unknown'];

// Plain-English renderings of feature tokens as short sentences (author, 2026-10-23). They name a shared rule
// skeleton, not identical rules: conditions and amounts are not part of a token.
const words=s=>s.replace(/_/g,' ');
const cap=s=>s.charAt(0).toUpperCase()+s.slice(1);
const article=w=>(/^[aeiou]/.test(w)?'an ':'a ')+w;
// A role set, a state or an action reference as a noun phrase: {hazard+target} → "a hazard/target".
function thing(ref,bare=false){
 if(ref==='none')return 'nothing';
 // A time-category state is a timer, delay or frame counter, never the flow of time (Time can … tokens say that).
 if(ref==='state:time')return bare?'time':'a timer';
 if(ref.startsWith('state:'))return (bare?'':'the ')+words(ref.slice(6));
 if(ref.startsWith('action:'))return 'the '+words(ref.slice(7))+' action';
 const roles=ref.replace(/[{}]/g,'').split('+').filter(Boolean);
 if(!roles.length)return 'an object without a role';
 return roles[0]==='player'&&roles.length===1?'the player':article(roles.map(words).join('/'));
}
const SIGNAL={press:'Press',hold:'Hold',release:'Release',absolute_position:'Point',relative_motion:'Slide',analog_value:'Analog input',discrete_direction:'Direction keys',gesture:'Gesture',path:'Trace a path',tap_frequency:'Tap rapidly'};
const SIGNAL_NOUN={press:'press input',hold:'hold input',release:'release input',absolute_position:'pointing at a position',relative_motion:'relative motion',analog_value:'analog input',discrete_direction:'direction keys',gesture:'gestures',path:'traced paths',tap_frequency:'tap rate'};
const TEMPORAL={continuous:'Input acts while held',instantaneous:'Input acts at once',release_triggered:'Input acts on release',duration_sensitive:'How long you hold matters',timing_sensitive:'When you press matters',sequence_sensitive:'The order of inputs matters'};
const OP={modify_state:'changes',destroy:'destroys',spawn:'spawns',move:'moves',damage:'damages',reflect:'reflects',transform:'transforms',attach:'attaches',detach:'detaches',consume_resource:'uses up',absorb:'absorbs'};
const OP_NOUN={modify_state:'a state change',destroy:'destruction',score:'scoring',spawn:'spawning',move:'movement',damage:'damage',reflect:'reflection',transform:'transformation',attach:'attaching',detach:'detaching',consume_resource:'resource use',absorb:'absorption'};
const TRIGGER={collision:'Collision',proximity:'Being near',alignment:'Alignment',attack:'An attack',timeout:'A timer (timeout)',periodic:'Every update (periodic)',input:'Input',destruction:'Destruction',collection:'Collecting',state_threshold:'Reaching a threshold'};
const RELATION={attached_to:'is attached to',targets:'targets',contains:'contains',follows:'follows',linked_to:'is linked to',owned_by:'is owned by'};
const SCORE_ON={collision:'Scores on collision',state_threshold:'Scores at a threshold',timeout:'Scores when a timer fires (timeout)',periodic:'Scores over time or distance (periodic)',collection:'Scores by collecting',destruction:'Scores by destroying',proximity:'Scores by being near',input:'Scores on input',attack:'Scores by attacking',alignment:'Scores by alignment'};
const SCORE_MOD={multiplier:'Score grows with a multiplier',chain:'Score grows with chains',risk:'Score grows with risk'};
const ENDS={collision:'on collision',objective_completion:'when the objective is done',objective_failure:'when the objective fails',player_exit:'when the player leaves',resource_depleted:'when a resource runs out',stage_clear:'when the stage is cleared',timeout:'when time runs out'};
const FIXED={
 'dimensions':v=>v.toUpperCase()+' space','boundary':v=>({bounded:'The playfield has edges',unbounded:'The playfield has no edges',wrap:'Edges wrap around'})[v],
 'connectivity':v=>({continuous:'Continuous space',grid:'Grid space',linear:'Space along a line',circular:'Space around a circle',network:'A network of places'})[v],
 'scrolling':v=>({none:'No scrolling',forced:'Forced scrolling',player_driven:'The player drives scrolling',mixed:'Mixed scrolling'})[v],
 'camera':v=>({fixed:'Fixed camera',forced_scroll:'The camera scrolls by itself',player_follow:'The camera follows the player',mixed:'Mixed camera',player_controlled:'The player controls the camera'})[v],
 'time':v=>({realtime:'Real time',turn_based:'Turn based',hybrid:'Real time and turns'})[v],
 'input_dependency':v=>({independent:'Time runs without input',action_advances:'Actions advance time',mixed:'Time partly follows input',input_modulates:'Input changes the pace of time'})[v],
 'timing':v=>({sequence:'Order matters',duration:'Duration matters',reaction_window:'React within a window',frequency:'Rate matters',synchronization:'Timing must match',release_timing:'Release timing matters'})[v],
 'structure':v=>({endless:'Endless',stages:'Played in stages',waves:'Played in waves',levels:'Played in levels',boss_cycles:'Repeating boss cycles',single_run:'A single run',single_objective:'A single objective'})[v],
 'advancement':v=>({objective_completion:'Advances by completing objectives',destruction:'Advances by destroying',survival_time:'Advances by surviving',collection:'Advances by collecting',distance:'Advances by distance',score:'Advances by score'})[v],
};
// asPlayer: the token exists only as another role of the player's own entity (role split, author 2026-10-23).
export function tokenText(token,asPlayer=false){return baseText(token)+(asPlayer?' (the player)':'');}
function baseText(token){
 // A common token replaced by its meaningful absence (tokens-0.9, author 2026-11-05).
 const ABSENT={'absent:state=score':'Tracks no score','absent:action=move':'Has no move action','absent:temporal=continuous':'No input acts while held'};
 if(ABSENT[token])return ABSENT[token];
 const [kind,rest='']=token.split(/=(.*)/s);
 const parts=rest.split('|');
 if(FIXED[kind])return FIXED[kind](rest)||cap(words(kind))+': '+words(rest);
 switch(kind){
  case 'signal':return 'Uses '+(SIGNAL_NOUN[rest]||words(rest));
  case 'temporal':return TEMPORAL[rest]||'Input timing: '+words(rest);
  // tokens-1.2 (author 2026-11-06): the key chosen is the operation.
  case 'key_range':return rest==='whole_keyboard'?'Uses the whole keyboard (the key chosen matters)':'Key range: '+words(rest);
  case 'signal>action':{const [s,a]=rest.split('>');return `${SIGNAL[s]||cap(words(s))} to ${words(a)}`;}
  // Purpose and mechanic tags (tokens-1.0, author 2026-11-06): the author's 2023 tag index vocabulary.
  case 'purpose':return 'Purpose: '+words(rest);
  case 'signal>purpose':{const [s,p]=rest.split('>');return `${SIGNAL[s]||cap(words(s))} to ${words(p)} (purpose)`;}
  case 'item>purpose':return 'An item lets the player '+words(rest);
  case 'tag':{const [c,v='']=rest.split(':');return `Mechanic tag “${c}: ${v}”`;}
  case 'action':{if(parts.length<3)return 'Can '+words(parts[0]);const continuous=parts[1].endsWith('true'),auto=parts[2].endsWith('true');
   return `${cap(words(parts[0]))} ${auto?'automatically':'by input'}, ${continuous?'continuously':'in one step'}`;}
  case 'interaction':{const [a,op,t]=parts,who=a==='none'?'the game':thing(a);
   // No actor means a rule of the game, not an opponent: say so instead of "The game meets/scores/destroys" (author, 2026-10-24).
   if(a==='none'&&op==='-')return t==='none'?'A rule with no direct effect':`A rule involves ${thing(t)} (no direct effect)`;
   if(a==='none'&&op==='score'&&t==='state:score')return 'Score is added by a rule (over time, on clearing, …)';
   // Actorless removal is mostly leaving the screen, timing out or running down (315 record effects: 174 threshold, 114 tick).
   if(a==='none'&&op==='destroy'&&t!=='player')return cap(`${thing(t)} is removed by a rule (off screen, timed out, …)`);
   if(op==='-')return cap(`${who} meets ${thing(t)} (no direct effect)`);
   if(op==='score')return cap(t==='state:score'?`${who} scores`:`${who} scores through ${thing(t)}`);
   // Moved by no actor: mostly enemies, walls, balls stepping every frame (251 of 279 record effects are per-tick).
   if(a==='none'&&op==='move'&&t==='state:position')return 'Things move on their own (enemies, walls, balls, …)';
   if(op==='move'&&t==='state:position')return cap(`${who} moves things`);
   // Taking an item is recorded as removing the collectible; there is no separate collect operation.
   if(a==='player'&&op==='destroy'&&t==='collectible')return 'The player picks up a collectible';
   // Removing a resource is mostly a pickup but not always (ramming, cutting, clearing on restart; token audit).
   if(a==='player'&&op==='destroy'&&t==='resource')return 'The player removes a resource (mostly pickups)';
   // A rule removing the player: falling out, leaving the area, being boxed in; once a finished order (Burger Stack).
   if(a==='none'&&op==='destroy'&&t==='player')return 'The player is removed by a rule (falling out, being boxed in, …)';
   return cap(`${who} ${OP[op]||words(op)} ${thing(t)}`);}
  case 'trigger_op':{const [tr,op]=parts,cause=TRIGGER[tr]||cap(words(tr));return op==='-'?`${cause} has no direct effect`:`${cause} causes ${OP_NOUN[op]||words(op)}`;}
  case 'relation':return cap(`${thing(parts[0])} ${RELATION[parts[1]]||words(parts[1])} ${thing(parts[2])}`);
  case 'transition':{const m=rest.match(/^-\{(.*)\}\+\{(.*)\}$/);if(!m)return words(rest);
   // Losing only the target role: a scored bar, a used island, a pressed walker; once an invincible ship (A7Xpg).
   if(m[1]==='target'&&!m[2])return 'Can no longer be hit or scored (target spent)';
   const [lose,gain]=[m[1],m[2]].map(x=>x?article(x.split('+').map(words).join('/')):'');
   return lose&&gain?`Stops being ${lose}, becomes ${gain}`:lose?`Stops being ${lose}`:`Becomes ${gain}`;}
  case 'state':return 'Tracks '+(rest==='time'?'a timer':rest==='distance'?'a distance to the next event':words(rest));
  case 'conversion':{const [input,out]=rest.split('>'),[what,consumed]=input.split('|'),a=thing(what,true),b=thing(out,true);
   // consumed: the input disappears ("used up") or stays; unrecorded keeps the neutral "turns into".
   return cap(consumed==='consumed=true'?`${a} is used up for ${b}`:consumed==='consumed=false'?`${a} earns ${b} and stays`:`${a} turns into ${b}`);}
  case 'persistence':{const n={placed_object:'Placed objects',terrain_change:'Terrain changes',movement_trace:'Movement traces',destruction_trace:'Destruction traces'}[parts[0]]||cap(words(parts[0]));return `${n} stay for the ${words(parts[1])}`;}
  case 'time_manipulation':return 'Time can '+({slow:'slow down',pause:'pause',reverse:'reverse',accelerate:'speed up'}[parts[0]]||words(parts[0]));
  case 'score_trigger':return SCORE_ON[rest]||'Scores on '+words(rest);
  case 'score_modifier':return SCORE_MOD[rest]||'Score depends on '+words(rest);
  case 'difficulty':{
   // A time-category target is a wait, spawn interval, duration or limit; direction is its length (data plan, 2026-10-24).
   if(parts[1]==='state:time')return parts[0]==='adaptive'?'Waits and durations adapt to the player':parts[0]==='cycle'?'Waits and durations cycle over play':`Waits and durations get ${parts[0]==='decrease'?'shorter':'longer'} over play`;
   // A distance-category target is the distance left before the next spawn or unlock (vocabulary 0.5, 2026-11-05).
   if(parts[1]==='state:distance')return parts[0]==='adaptive'?'Distances to the next event adapt to the player':parts[0]==='cycle'?'Distances to the next event cycle over play':`Distances to the next event get ${parts[0]==='decrease'?'shorter':'longer'} over play`;
   const what=thing(parts[1]).replace(/^(the|a) /,'');return parts[0]==='adaptive'?`${cap(what)} adapts to the player`:`${cap(what)} ${parts[0]==='cycle'?'cycles':parts[0]+'s'} over play`;}
  case 'termination':{const scope={run:'The run',life:'A life',round:'A round',stage:'A stage'}[parts[0]]||cap(words(parts[0]));return `${scope} ends ${ENDS[parts[2]]||'by '+words(parts[2])} (${parts[1]})`;}
  case 'penalty':return `A loss does not end the ${words(rest.replace('continues:',''))}`;
  default:return words(token);
 }
}

export function formatAxisValue(axis,v){return axis==='automation'?(Math.round(v*100)/100).toString():axis==='isolation'?(Math.round(v*1000)/1000).toString():String(v);}

// Groups: one hue per group at a level; unstable groups are drawn fainter and never named (author, 2026-10-23).
export function groupColor(index){return `hsl(${Math.round(index*137.508)%360} 52% 60%)`;}
// One-line places (map labels, titles, status) separate items with " / "; the detail lists put one per line.
// A stable group whose every shared token is common across the catalog has no distinctive rule to name it (2026-11-05).
export function groupName(c,limit=2){const parts=c.name_tokens.map(t=>tokenText(t.token,t.player_entity_share>=.5));if(!parts.length)return 'A group with no distinctive rules';return parts.slice(0,limit).join(' / ')+(parts.length>limit?' / …':'');}
// Similarity bar: each compared category's share of the weighted comparison, and how much of it is shared.
export function similarityParts(entry,weights){
 const active=CATEGORIES.filter(c=>entry.categories[c]!==null&&entry.categories[c]!==undefined),total=active.reduce((s,c)=>s+weights[c],0);
 return active.map(c=>({category:c,share:weights[c]/total,shared:1-entry.categories[c]}));
}
