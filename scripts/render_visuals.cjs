// Render BPMN with bpmn-js, and original SVGs with resvg.
// Usage: node scripts/render_visuals.cjs DEPENDENCY_DIR CHROME_EXECUTABLE
const fs=require('node:fs'),path=require('node:path'),cp=require('node:child_process'),{createRequire}=require('node:module');
const root=path.resolve(__dirname,'..');
if(!process.argv[2]||!process.argv[3])throw Error('Supply dependency directory (bpmn-js, @resvg/resvg-js) and Chrome executable');
const deps=path.resolve(process.argv[2]),chrome=path.resolve(process.argv[3]),req=createRequire(path.join(deps,'package.json'));
const {Resvg}=req('@resvg/resvg-js');
const os=require('node:os');
const work=fs.mkdtempSync(path.join(os.tmpdir(),'triz-render-'));
try {
const viewer=fs.readFileSync(path.join(deps,'node_modules/bpmn-js/dist/bpmn-viewer.production.min.js'),'utf8');
for(const lang of ['ru','en','ariz']){
 const base=lang==='ariz'?path.join(root,'skills/triz/assets/ariz'):path.join(root,'models','problem-solving.'+lang),xml=fs.readFileSync(base+'.bpmn','utf8');
 const script=`(async()=>{try{const v=new BpmnJS({container:'#canvas'});const r=await v.importXML(${JSON.stringify(xml).replaceAll('</script','<\\/script')});const svg=(await v.saveSVG()).svg;document.querySelector('#result').textContent=btoa(unescape(encodeURIComponent(JSON.stringify({svg,warnings:r.warnings.map(x=>x.message)}))));}catch(e){document.querySelector('#result').textContent=btoa(JSON.stringify({error:e.message}));}})()`;
 const page=path.join(work,lang+'.html');fs.writeFileSync(page,'<!doctype html><meta charset="utf-8"><div id="canvas" style="width:1800px;height:800px"></div><pre id="result"></pre><script>'+viewer+'</script><script>'+script+'</script>');
 const result=cp.spawnSync(chrome,['--headless','--disable-gpu','--no-first-run','--allow-file-access-from-files','--user-data-dir='+path.join(work,'profile-'+lang),'--dump-dom','--virtual-time-budget=10000','file:///'+page.replaceAll('\\','/')],{encoding:'utf8',timeout:45000,maxBuffer:10e6,windowsHide:true});
 const found=(result.stdout||'').match(/<pre id="result">([^<]+)<\/pre>/);
 if(!found)throw Error('Browser rendering failed: '+JSON.stringify({status:result.status,error:result.error?.message,stdout:result.stdout?.slice(-500),stderr:result.stderr?.slice(-700)}));
 const data=JSON.parse(Buffer.from(found[1],'base64').toString('utf8'));
 if(data.error||data.warnings.length)throw Error(JSON.stringify(data));
 let svg=data.svg.replace(/^.*?(?=<svg)/s,'').replace(/url\('#([^']+)'\)/g,'url(#$1)');
 const w=Number(svg.match(/\bwidth="([\d.]+)"/)[1]),h=Number(svg.match(/\bheight="([\d.]+)"/)[1]);
 const title=lang==='ariz'?'ARIZ-85C / 85V · working route':lang==='ru'?'ТРИЗ · процесс решения задачи':'TRIZ · problem-solving process';
 const sub=lang==='ariz'?'40 numbered steps in ariz.md · descriptive map · record unresolved evidence':lang==='ru'?'Описательная модель · роли могут совмещаться · не исполняется автоматически':'Descriptive model · roles may be combined · not an automated workflow';
 svg=`<svg xmlns="http://www.w3.org/2000/svg" width="${w+40}" height="${h+145}" viewBox="0 0 ${w+40} ${h+145}"><rect width="100%" height="100%" fill="white"/><text x="28" y="38" font-family="Arial" font-size="28" fill="#142c38">${title}</text><text x="28" y="68" font-family="Arial" font-size="16" fill="#52636b">${sub}</text>${svg.replace('<svg ', '<svg x="20" y="95" ')}<text x="28" y="${h+128}" font-family="Arial" font-size="14" fill="#52636b">Danila Kolesnikov · github.com/kda7889/triz</text></svg>`;
 fs.writeFileSync(base+'.svg',svg);
 console.log(`${lang}: BPMN import, 0 warnings`);
}
for(const folder of ['assets','models','skills/triz/assets'])for(const file of fs.readdirSync(path.join(root,folder)).filter(x=>x.endsWith('.svg'))){
 const src=path.join(root,folder,file),svg=fs.readFileSync(src,'utf8');
 fs.writeFileSync(src.replace(/\.svg$/,'.png'),new Resvg(svg,{fitTo:{mode:'width',value:2400},font:{loadSystemFonts:true}}).render().asPng());
}
console.log('SVG and PNG exports updated.');
} finally {
 const resolved=path.resolve(work),tempRoot=path.resolve(os.tmpdir());
 if(path.dirname(resolved)!==tempRoot || !path.basename(resolved).startsWith('triz-render-'))throw Error('Unsafe temporary directory');
 fs.rmSync(resolved,{recursive:true,force:true,maxRetries:5,retryDelay:200});
}
