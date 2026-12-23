const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const k of ['reelf','reelg']){const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto('file://'+__dirname+'/thumb.html#'+k);await p.waitForTimeout(800);await p.screenshot({path:__dirname+'/ep4_short_cover_'+(k=='reelf'?'food':'cities')+'.jpg',type:'jpeg',quality:90});await p.close()}
await b.close()})();
