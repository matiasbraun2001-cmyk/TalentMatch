const {chromium}=require('/opt/node22/lib/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--no-sandbox']});
for(const vp of [{width:1280,height:800},{width:390,height:800}]){
const p=await b.newPage({viewport:vp});const errs=[];p.on('pageerror',e=>errs.push(e.stack.slice(0,300)));
await p.route(/cdnjs/,r=>r.abort());
await p.goto('file:///tmp/tm/talentmatch.html');
const vis=async()=>p.evaluate(()=>['histd','drawer','tour','alertbox','cbub','gate'].map(id=>{const e=document.getElementById(id);return id+':'+(getComputedStyle(e).display!=='none'?'VIS':'-')}).join(' '));
console.log(vp.width,'start',await vis());
await p.fill('#lmail','m@x.com');await p.fill('#lpass','1');await p.click('#login button[type=submit], #login .cta');await p.waitForTimeout(3500);
console.log('after login',await vis());await p.screenshot({path:`/tmp/tmbuild/s${vp.width}a.png`});
await p.click('#tx');await p.waitForTimeout(300);console.log('after tour X',await vis());
await p.click('#histbtn');await p.waitForTimeout(300);console.log('hist open',await vis());await p.screenshot({path:`/tmp/tmbuild/s${vp.width}h.png`});
await p.click('#hclose');await p.waitForTimeout(300);console.log('hist closed',await vis());
await p.click('#histbtn');await p.waitForTimeout(200);await p.keyboard.press('Escape');await p.waitForTimeout(200);console.log('hist esc',await vis());
await p.click('#opensearch');await p.waitForTimeout(300);console.log('drawer',await vis());await p.click('#closesearch');await p.waitForTimeout(300);console.log('drawer closed',await vis());
await p.click('#helpbtn');await p.waitForTimeout(300);await p.keyboard.press('Escape');await p.waitForTimeout(200);console.log('tour esc',await vis());
await p.click('#logout');await p.waitForTimeout(300);console.log('logout',await vis());
console.log('errs',errs);await p.close()}
await b.close()})();
