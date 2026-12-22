const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();
for(const [k,w,h] of [['a',1280,720],['b',1280,720],['c',1280,720],['reel',1080,1920]]){const p=await b.newPage({viewport:{width:w,height:h}});
await p.goto('file://'+__dirname+'/thumb.html#'+k);await p.waitForTimeout(700);await p.screenshot({path:__dirname+'/'+(k=='reel'?'ep3_reel_cover_1080x1920':'ep3_thumb_'+k)+'.jpg',type:'jpeg',quality:92});await p.close()}
await b.close()})();
