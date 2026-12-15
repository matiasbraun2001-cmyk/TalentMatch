import sys,re
p=sys.argv[1];s=open(p).read()
i=s.index('window.nvBeep=(force)=>{');j=s.index('\n',i)
new='''window.nvBeep=(force)=>{if(!force&&!SND)return;try{const C=window.AudioContext||window.webkitAudioContext,a=new C(),t0=a.currentTime;
 /* sonido de Nuvi: tres notas alegres tipo marimba */
 [[880,0],[1175,.14],[1480,.28]].forEach(([f,d],k)=>{const last=k===2,dur=last?.55:.3;[[1,.16],[4,.05]].forEach(([m,v])=>{const o=a.createOscillator(),g=a.createGain();o.type="sine";o.frequency.value=f*m;g.gain.setValueAtTime(.0001,t0+d);g.gain.exponentialRampToValueAtTime(v,t0+d+.01);g.gain.exponentialRampToValueAtTime(.0001,t0+d+dur);o.connect(g);g.connect(a.destination);o.start(t0+d);o.stop(t0+d+dur+.02)})});
 setTimeout(()=>a.close?.(),1200)}catch{}};'''
s=s[:i]+new+s[j:]
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 11:50',s)
open(p,'w').write(s)
