import {chromium} from '@playwright/test';
import fs from 'node:fs';
const url=process.env.TEST_URL||'http://127.0.0.1:5188';
const browser=await chromium.launch({channel:'chrome',headless:true,args:['--use-angle=d3d11']});
fs.mkdirSync('evidence',{recursive:true});const reports=[];
for(const mobile of [false,true]){
 const page=await browser.newPage({viewport:mobile?{width:390,height:844}:{width:1440,height:1000},isMobile:mobile,hasTouch:mobile,deviceScaleFactor:1});const errors=[];
 page.on('pageerror',e=>errors.push(String(e)));page.on('response',r=>{if(r.status()>=400&&r.url().startsWith(url))errors.push(`${r.status()} ${r.url()}`)});
 await page.goto(url);await page.waitForFunction(()=>window.twin?.ready,{timeout:90000});await page.waitForTimeout(1500);
 await page.screenshot({path:`evidence/${mobile?'phone':'desktop'}-arrival.png`});
 for(const view of ['piazza','lawn','pole','promenade','capitals','shutters','upper','dining','chandelier','window','landscape']){await page.locator(`[data-view="${view}"]`).click();await page.waitForTimeout(2100);if(await page.evaluate(()=>window.twin.view)!==view)throw Error('View did not change');await page.screenshot({path:`evidence/${mobile?'phone':'desktop'}-${view}.png`});
 if(view==='lawn'){
   await page.locator('#compare').click();
   const valid=await page.locator('#east-render').evaluate(c=>{
     const pixels=c.getContext('2d').getImageData(0,0,c.width,c.height).data;
     const colors=new Set();
     for(let i=0;i<pixels.length;i+=400)colors.add(pixels[i]);
     return colors.size>30 && c.closest('dialog').scrollWidth<=c.closest('dialog').clientWidth;
   });
   if(!valid)throw Error('Blank or overflowing comparison');
   await page.locator('#photo img').evaluate(img=>img.decode());
   await page.screenshot({path:'evidence/'+(mobile?'phone':'desktop')+'-photo.png'});
   await page.locator('#photo .close').click();
   if(await page.locator('#photo').isVisible())throw Error('Photo did not close');
 }
 if(['pole','lawn','upper','promenade','window'].includes(view)){await page.locator('#clear-view').click();if(await page.locator('.intro').isVisible()||await page.locator('.views').isVisible())throw Error('Clear view panels still visible');if(await page.locator('#clear-view').getAttribute('aria-pressed')!=='true')throw Error('Clear view state incorrect');if(!await page.locator('#status').isVisible())throw Error('Reconstruction label missing');if(await page.evaluate(()=>getComputedStyle(document.querySelector('#world'),'::after').display)!=='none')throw Error('Clear view gradient remains');await page.screenshot({path:`evidence/${mobile?'phone':'desktop'}-${view}-clear.png`});if(mobile)await page.locator('#clear-view').click();else await page.keyboard.press(view==='window'?'Escape':'h');if(!await page.locator('.intro').isVisible()||await page.locator('#clear-view').getAttribute('aria-pressed')!=='false')throw Error('Controls did not restore');if(await page.evaluate(()=>window.twin.view)!==view)throw Error('Clear view changed destination')}}
 await page.locator('#archive').click();if(!await page.locator('#archive-dialog').isVisible())throw Error('Archive not visible');await page.locator('#archive-dialog .close').click();await page.locator('#sources').click();await page.locator('#sources-dialog .close').click();
 if(!mobile){await page.locator('#trees').click();if(await page.locator('#trees').getAttribute('aria-pressed')!=='false')throw Error('Tree toggle failed')}
 const report={mobile,errors,state:await page.evaluate(()=>window.twin),overflow:await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth)};reports.push(report);await page.close();
}
await browser.close();fs.writeFileSync('evidence/check.json',JSON.stringify(reports,null,2));console.log(JSON.stringify(reports,null,2));if(reports.some(r=>r.errors.length||r.overflow||r.state.lawnVertices!==1602))process.exit(1);
