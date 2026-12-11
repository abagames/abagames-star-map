// Counts the browser tests expect, read from the generated data, so adding a work to the catalog or a variant to
// the Atlas does not mean editing the tests.
const fs=require('fs'),path=require('path');
const root=path.join(__dirname,'..');
const read=file=>JSON.parse(fs.readFileSync(path.join(root,file),'utf8'));
const works=read('docs/data/works.json').works;
module.exports={
 entries:works.length,                                      // catalog entries (Categories / Timeline points)
 categories:new Set(works.map(w=>w.platform_name)).size,    // catalog categories
 playable:works.filter(w=>w.link_type==='play').length,     // entries kept by the "play" filter
 variants:read('docs/data/atlas/variants.json').variants.length, // Mechanics points
};
