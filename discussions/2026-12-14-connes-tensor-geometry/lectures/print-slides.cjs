/* Node.js with Playwright, using Chromium. Runs locally against the built pages. */
const {chromium}=require("playwright");
const path=require("node:path"), {pathToFileURL}=require("node:url");
const root=path.resolve(process.env.WINDING_OUTPUT||'public');
(async()=>{
 const options={headless:true};
 if(process.env.CHROME_PATH)options.executablePath=process.env.CHROME_PATH;
 const browser=await chromium.launch(options);
 try{
  for(const name of ["04-arithmetic","05-connes"]){
   const f=path.join(root,name),page=await browser.newPage({viewport:{width:1280,height:720},colorScheme:'light'});
   await page.goto(pathToFileURL(path.join(f,'slides.html')).href);
   await page.emulateMedia({media:'print'});
   await page.evaluate(()=>document.fonts.ready);
   let stats=await page.evaluate(()=>[...document.querySelectorAll('section.panel')].map(e=>{
    const rect=e.getBoundingClientRect();
    const below=Math.ceil(Math.max(...[...e.querySelectorAll('.points,.panel h2,.lab,.stage')].map(v=>v.getBoundingClientRect().bottom))-rect.bottom);
    return [e.id,below,Math.max(0,e.scrollWidth-e.clientWidth)]
   }));
   console.log(name,stats.length,'slides. Bottom spare px',Math.min(...stats.map(t=>-t[1])));
   if(stats.some(t=>t[1]>0||t[2]>1))throw new Error(JSON.stringify(stats.filter(t=>t[1]>0||t[2]>1)));
   await page.evaluate(()=>{document.title=document.querySelector('h1').textContent+' · Winding and arithmetic'});
   await page.pdf({path:path.join(f,'slides.pdf'),preferCSSPageSize:true,printBackground:true,tagged:true,outline:true});
   await page.close()
  }
 }finally{await browser.close()}
})().catch(err=>{console.error(err);process.exitCode=1});
