const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
for(const vp of [{width:1280,height:900},{width:390,height:844}]){
const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,200)));
await p.route(/cdnjs/,r=>r.abort());
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-mailask:m@x.com','"no"');
 const saved=[];window.__saved=saved;window.claude={use:async n=>n==='downloads'?{save:async o=>{saved.push([o.filename,await o.data.text()])}}:null}});
await p.goto('file:///tmp/tm/talentmatch.html');
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(8000);
await p.evaluate(()=>{document.getElementById('cbub').hidden=true});
await p.evaluate(()=>document.querySelector('#compare h3').scrollIntoView());await p.waitForTimeout(200);
await p.screenshot({path:`/tmp/tmbuild/b${vp.width}.png`});
await p.evaluate(()=>document.getElementById('report').scrollIntoView());await p.waitForTimeout(300);
await p.screenshot({path:`/tmp/tmbuild/g${vp.width}.png`});
// agenda
await p.click('#report [data-agendar]');await p.waitForTimeout(300);console.log('qs',(await p.textContent('#agq')).slice(0,150));
await p.screenshot({path:`/tmp/tmbuild/a${vp.width}.png`});
await p.click('#agsave');await p.waitForTimeout(400);console.log('agenda:',(await p.textContent('#agenda')).replace(/\s+/g,' ').slice(0,200));
await p.click('#agics');await p.waitForTimeout(300);
// devolución
await p.selectOption('#compare select[data-estado]','No sigue');await p.waitForTimeout(300);console.log('chispa:',await p.textContent('#ctext'));
await p.click('#cact button');await p.waitForTimeout(300);console.log('fb:',(await p.inputValue('#fbtext')).slice(0,400));
await p.screenshot({path:`/tmp/tmbuild/f${vp.width}.png`});
await p.click('#fbdl');await p.waitForTimeout(200);
console.log('saved',JSON.stringify((await p.evaluate(()=>window.__saved)).map(x=>[x[0],x[1].slice(0,120)])));
console.log('errs',errs);await p.close()}
await b.close()})();
