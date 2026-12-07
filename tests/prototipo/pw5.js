const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
for(const vp of [{width:1280,height:900},{width:390,height:844}]){
const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,200)));
await p.route(/cdnjs/,r=>r.abort());
await p.addInitScript(()=>{localStorage.setItem('tm-tour','1');localStorage.setItem('tm-mailask:m@x.com','"no"')});
await p.goto('file:///tmp/tm/talentmatch.html');
await p.screenshot({path:`/tmp/tmbuild/n_login${vp.width}.png`});
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.check('#lterms');await p.click('#lgo');await p.waitForTimeout(8000);
await p.screenshot({path:`/tmp/tmbuild/n_home${vp.width}.png`});
console.log('grin after load?',await p.getAttribute('#chispa','class'));
await p.evaluate(()=>{document.getElementById('cbub').hidden=true});
await p.evaluate(()=>document.querySelector('.clipm').scrollIntoView({block:'center'}));
await p.click('.clipb');await p.waitForTimeout(200);await p.screenshot({path:`/tmp/tmbuild/n_clip${vp.width}.png`});
await p.click('[data-twrite]');await p.waitForTimeout(200);
await p.fill('textarea[data-twtext]','Resolvió el ejercicio de React con hooks, explicó bien su razonamiento y escribió dos tests.');
await p.click('[data-twok]');await p.waitForTimeout(300);
console.log('notas ->',(await p.textContent('#report .aisec')).replace(/\s+/g,' ').slice(0,120),'| chispa',await p.getAttribute('#chispa','class'));
await p.click('#report [data-agendar]');await p.fill('#aglink','https://zoom.us/j/123');await p.click('#agsave');await p.waitForTimeout(400);
const hrefs=await p.$$eval('#agenda a.calb',a=>a.map(x=>x.href.slice(0,140)));console.log(hrefs);
await p.evaluate(()=>document.getElementById('agenda').scrollIntoView());await p.screenshot({path:`/tmp/tmbuild/n_ag${vp.width}.png`});
console.log('errs',errs);await p.close()}
await b.close()})();
