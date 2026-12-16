# 16/12 (k): logo con el símbolo del ícono B; vista de calendario fiel a Google Calendar
import sys,re
p=sys.argv[1];s=open(p).read()
ICON='<svg viewBox="0 0 200 200" aria-hidden="true" class="nvsym nvicon" style="aspect-ratio:1/1"><rect width="200" height="200" rx="44" fill="#0F4D47"/><path d="M56 156V100a44 44 0 0 1 88 0v56" fill="none" stroke="#D4AF7C" stroke-width="18"/><circle cx="84" cy="108" r="9" fill="#F1F5F6"/><circle cx="116" cy="108" r="9" fill="#F1F5F6"/><path d="M82 130q18 15 36 0" fill="none" stroke="#F1F5F6" stroke-width="7" stroke-linecap="round"/></svg>'
head_end=s.index('<script')
head=s[:head_end]
head,n=re.subn(r'<svg viewBox="(?:110 274 266 240|156 286 174 210)" aria-hidden="true" class="nvsym [^"]*" style="[^"]*">.*?</svg>',ICON,head,flags=re.S)
assert n==3,n
s=head+s[head_end:]
# calendario
a=s.index('if(kind==="cal"){');b=s.index('}else{const tn=tone===')
cal=r'''if(kind==="cal"){const iv=c.entrevista;if(!iv)return;$("dptitle").textContent="Así se vería en Google Calendar";
  const d=new Date(iv.fecha+"T"+(iv.hora||"10:00")),dur=iv.dur||45,fin=new Date(d.getTime()+dur*60000);
  const wk=(d.getDay()+6)%7,ND=wk>4?7:5,mon=new Date(d);mon.setDate(d.getDate()-wk);
  const DN=["LUN","MAR","MIÉ","JUE","VIE","SÁB","DOM"],now=new Date(),same=(x,y)=>x.toDateString()===y.toDateString();
  const hh=x=>String(x.getHours()).padStart(2,"0")+":"+String(x.getMinutes()).padStart(2,"0");
  const h12=h=>h===0?"12 a. m.":h<12?h+" a. m.":h===12?"12 p. m.":(h-12)+" p. m.";
  const start=Math.max(0,d.getHours()-2),RH=48,hours=[0,1,2,3,4,5,6].map(k=>start+k).filter(h=>h<24);
  const top=((d.getHours()-start)*60+d.getMinutes())/60*RH,ht=Math.max(22,dur/60*RH);
  const days=Array.from({length:ND},(_,k)=>{const x=new Date(mon);x.setDate(mon.getDate()+k);return `<div class="gcd${same(x,now)?" hoy":""}"><small>${DN[k]}</small><b>${x.getDate()}</b></div>`}).join("");
  const mes=d.toLocaleDateString("es-AR",{month:"long",year:"numeric"}).replace(" de "," de ");
  const when=d.toLocaleDateString("es-AR",{weekday:"long",day:"numeric",month:"long"});
  const pres=iv.mod==="Presencial",link=iv.link||"https://meet.google.com/abc-defg-hij";
  const guests=[["RR. HH.","Organizador"],...(iv.quien?iv.quien.split(/\s*(?:,| y )\s*/).filter(Boolean).map(x=>[x,""]):[]),[BLIND?alias(i):c.name,""]];
  const tl=esc("Entrevista con "+(BLIND?alias(i):c.name)),cl=wk>=2&&ND===5||wk>=4?"l":"r";
  const meet=`<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path fill="#00832d" d="M3 8h11v8H3z"/><path fill="#0066da" d="M14 10.5 21 7v10l-7-3.5z"/><path fill="#ea4335" d="M3 8l3-3h8v3z"/><path fill="#ffba00" d="M3 16l3 3h8v-3z"/></svg>`;
  b.innerHTML=`<div class="gc"><div class="gct"><span class="gcb">☰</span><span class="gcl"><i>${now.getDate()}</i></span><span class="gcn">Calendar</span><span class="gch">Hoy</span><span class="gcb">‹</span><span class="gcb">›</span><b class="gcm">${esc(mes)}</b><span class="gcv">Semana ▾</span></div>
  <div class="gcbody"><div class="gcgrid" style="--nd:${ND}"><div class="gcdays"><i></i>${days}</div><div class="gcrows" style="--rh:${RH}px">${hours.map(h=>`<div class="gcr"><span>${h12(h)}</span></div>`).join("")}<div class="gcev" style="top:${top}px;height:${ht}px;left:calc(56px + ${wk}*((100% - 56px)/${ND}) + 2px);width:calc((100% - 56px)/${ND} - 8px)"><b>${tl}</b><br>${hh(d)} – ${hh(fin)}</div></div></div>
  <div class="gcpop ${cl}"><div class="gctools"><span>✎</span><span>🗑</span><span>✉</span><span>⋮</span><span>✕</span></div>
  <div class="gcrow"><i class="gcdot"></i><div><div class="gctit">${tl}</div><div class="gcsub">${esc(when)} ⋅ ${hh(d)} – ${hh(fin)}</div></div></div>
  ${pres?`<div class="gcrow"><span class="gcic">📍</span><div><a class="gclnk">${esc(iv.dir||"Dirección a confirmar")}</a></div></div>`:`<div class="gcrow"><span class="gcic">${meet}</span><div><span class="gcjoin">Unirse con Google Meet</span><div class="gcsm">${esc(link.replace(/^https?:\/\//,""))}</div></div></div>`}
  <div class="gcrow"><span class="gcic">👥</span><div><div class="gcg">${guests.length} invitados</div><div class="gcsm">1 sí · ${guests.length-1} pendientes</div>${guests.map(g=>`<div class="gcgu"><u>${esc(g[0].slice(0,1).toUpperCase())}</u><span>${esc(g[0])}${g[1]?`<small>${g[1]}</small>`:""}</span></div>`).join("")}</div></div>
  ${iv.notas?`<div class="gcrow"><span class="gcic">≡</span><div>${esc(iv.notas)}</div></div>`:""}
  <div class="gcrow"><span class="gcic">📅</span><div>Entrevistas · NUVORA</div></div></div></div></div>`;
 '''
s=s[:a]+cal+s[b:]
css='''/* 16/12 (k): logo = ícono B; calendario fiel a Google */
.logo svg.nvicon{width:34px;height:34px;border-radius:9px}.nvbrand .logo svg.nvicon{width:66px;height:66px;border-radius:15px}#nvside .nvlogo svg.nvicon{width:30px;height:30px}
@media(max-width:860px){.nvbrand .logo svg.nvicon{width:44px;height:44px}}
.gc{font-family:"Google Sans",Roboto,Arial,sans-serif;background:#fff;color:#3c4043;border:1px solid #dadce0;border-radius:8px;overflow:hidden}
.gct{display:flex;align-items:center;gap:12px;padding:8px 14px;border-bottom:1px solid #dadce0;background:#fff;color:#3c4043}.gcb{width:30px;text-align:center;font-size:18px;color:#5f6368}.gcl{width:30px;height:30px;border:2px solid #4285f4;border-top-width:7px;border-radius:5px;display:grid;place-items:center;font:700 13px Arial;color:#1a73e8}.gcl i{font-style:normal}.gcn{font-size:20px;color:#5f6368;margin-right:10px}.gch{border:1px solid #dadce0;border-radius:4px;padding:6px 14px;font-size:14px;font-weight:500}.gcm{font-size:20px;font-weight:400;margin-left:6px;text-transform:none}.gcv{margin-left:auto;border:1px solid #dadce0;border-radius:4px;padding:6px 12px;font-size:14px}
.gcbody{position:relative;padding:6px 8px 10px;min-height:400px}.gcgrid{width:100%}.gcdays{display:grid;grid-template-columns:56px repeat(var(--nd),1fr);text-align:center;border-bottom:1px solid #dadce0;padding-bottom:4px}.gcd small{display:block;font-size:11px;letter-spacing:.8px;color:#70757a;font-weight:500}.gcd b{display:inline-grid;place-items:center;width:42px;height:42px;font-size:24px;font-weight:400;color:#3c4043;border-radius:50%}.gcd.hoy b{background:#1a73e8;color:#fff}.gcd.hoy small{color:#1a73e8}
.gcrows{position:relative}.gcr{height:var(--rh);border-top:1px solid #dadce0;position:relative;font-size:10px;color:#70757a}.gcr span{position:absolute;top:-7px;left:0;width:50px;text-align:right;background:#fff;padding-right:6px}.gcrows{background-image:linear-gradient(90deg,transparent 55px,#dadce0 55px,#dadce0 56px,transparent 56px)}
.gcev{position:absolute;background:#039be5;color:#fff;border-radius:4px;padding:3px 6px;font-size:12px;line-height:1.3;overflow:hidden;box-sizing:border-box;border:1px solid #fff}.gcev b{font-weight:500;display:block;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.gcpop{position:absolute;top:70px;width:min(390px,92%);background:#fff;border-radius:8px;box-shadow:0 8px 10px 1px rgba(60,64,67,.14),0 3px 14px 2px rgba(60,64,67,.12),0 5px 5px -3px rgba(60,64,67,.2);padding:10px 20px 16px;font-size:14px;z-index:2}.gcpop.r{right:14px}.gcpop.l{left:70px}
.gctools{display:flex;justify-content:flex-end;gap:16px;color:#5f6368;font-size:16px;padding:2px 0 8px}.gcrow{display:flex;gap:14px;margin-top:12px;align-items:flex-start}.gcic{width:20px;flex:none;text-align:center;color:#5f6368;font-size:15px}.gcdot{width:14px;height:14px;border-radius:4px;background:#039be5;flex:none;margin:8px 3px 0}
.gctit{font-size:22px;color:#3c4043;line-height:1.25}.gcsub{font-size:14px;color:#5f6368;margin-top:2px}.gcjoin{display:inline-block;background:#1a73e8;color:#fff;border-radius:4px;padding:8px 16px;font-weight:500;font-size:14px}.gcsm{font-size:12px;color:#5f6368;margin-top:4px}.gclnk{color:#1a73e8}.gcg{font-size:14px;color:#3c4043}.gcgu{display:flex;gap:10px;align-items:center;margin-top:8px}.gcgu u{text-decoration:none;width:26px;height:26px;border-radius:50%;background:#8e24aa;color:#fff;display:grid;place-items:center;font-size:12px}.gcgu:nth-of-type(2) u{background:#039be5}.gcgu:nth-of-type(3) u{background:#0b8043}.gcgu small{display:block;color:#70757a;font-size:12px}
'''
i=s.rindex('</style>',0,s.index('<script'));s=s[:i]+css+s[i:]
open(p,'w').write(s)
