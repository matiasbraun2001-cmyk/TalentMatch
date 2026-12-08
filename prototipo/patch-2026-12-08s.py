# Matias 2026-12-08: la torta lleva flechitas con el nombre de cada área y su valor, sin tener que mirar la leyenda.
import sys
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(c,a[:90]);s=s.replace(a,b)
rep("""function pie(parts,total){
 let a=-Math.PI/2,out="";const R=100,cx=110,cy=110;
 const segs=[...parts.map((p,i)=>({v:p.v,c:col(i)})),{v:Math.max(0,100-total),c:"var(--miss)"}];
 for(const s of segs){if(s.v<=0.05)continue;const b=a+s.v/100*2*Math.PI;
  if(s.v>=99.95){out+=`<circle cx="${cx}" cy="${cy}" r="${R}" fill="${s.c}"/>`;break}
  const L=b-a>Math.PI?1:0;out+=`<path d="M${cx},${cy} L${cx+R*Math.cos(a)},${cy+R*Math.sin(a)} A${R},${R} 0 ${L} 1 ${cx+R*Math.cos(b)},${cy+R*Math.sin(b)} Z" fill="${s.c}" stroke="var(--card)" stroke-width="2"/>`;a=b}
 return `<svg class="pie" viewBox="0 0 220 220" role="img" aria-label="Composición del puntaje">${out}</svg>`;
}""","""function pie(parts,total){
 let a=-Math.PI/2,out="";const R=80,cx=240,cy=140,W0=480,H0=280;
 const nf=v=>v.toLocaleString("es-AR",{maximumFractionDigits:1});
 const segs=[...parts.map((p,i)=>({v:p.v,c:col(i),t:CATS[i]?.short||"Cursos"})),{v:Math.max(0,100-total),c:"var(--miss)",t:"Le falta"}];
 const labs=[];
 for(const s of segs){if(s.v<=0.05)continue;const b=a+s.v/100*2*Math.PI;
  if(s.v>=99.95)out+=`<circle cx="${cx}" cy="${cy}" r="${R}" fill="${s.c}"/>`;
  else{const L=b-a>Math.PI?1:0;out+=`<path d="M${cx},${cy} L${cx+R*Math.cos(a)},${cy+R*Math.sin(a)} A${R},${R} 0 ${L} 1 ${cx+R*Math.cos(b)},${cy+R*Math.sin(b)} Z" fill="${s.c}" stroke="var(--card)" stroke-width="2"/>`}
  const m=(a+b)/2;labs.push({m,t:s.t,v:s.v,c:s.c,right:Math.cos(m)>=0,y:cy+(R+16)*Math.sin(m)});a=b}
 /* flechas: cada etiqueta afuera, del lado de su porción, sin pisarse */
 for(const side of [true,false]){const g=labs.filter(l=>l.right===side).sort((x,y)=>x.y-y.y);
  for(let k=0;k<g.length;k++)g[k].y=Math.max(g[k].y,k?g[k-1].y+22:14);
  if(g.length&&g[g.length-1].y>H0-12){g[g.length-1].y=H0-12;for(let k=g.length-2;k>=0;k--)g[k].y=Math.min(g[k].y,g[k+1].y-22)}}
 let lab="";for(const l of labs){const x0=cx+R*Math.cos(l.m),y0=cy+R*Math.sin(l.m),x1=cx+(R+10)*Math.cos(l.m),y1=cy+(R+10)*Math.sin(l.m);
  const ex=l.right?cx+R+16:cx-R-16;const tx=l.right?ex+6:ex-6;
  lab+=`<path d="M${x0.toFixed(1)},${y0.toFixed(1)} L${x1.toFixed(1)},${y1.toFixed(1)} L${ex},${l.y.toFixed(1)}" fill="none" stroke="var(--mute)" stroke-width="1.3" marker-start="url(#pieArr)"/><text x="${tx}" y="${(l.y+4.5).toFixed(1)}" text-anchor="${l.right?"start":"end"}" font-size="16" fill="var(--ink)"><tspan font-weight="700">${esc(l.t)}</tspan> <tspan fill="var(--mute)">${nf(l.v)}</tspan></text>`}
 return `<svg class="pie pie-lab" viewBox="0 0 ${W0} ${H0}" role="img" aria-label="Composición del puntaje: ${labs.map(l=>l.t+" "+nf(l.v)).join(", ")}"><defs><marker id="pieArr" viewBox="0 0 8 8" refX="1" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M8,0 L0,4 L8,8 z" fill="var(--mute)"/></marker></defs>${out}${lab}</svg>`;
}""")
rep(".pie{width:100%;max-width:240px;aspect-ratio:1;display:block;margin:14px 0 10px}",".pie{width:100%;max-width:240px;aspect-ratio:1;display:block;margin:14px 0 10px}.pie.pie-lab{max-width:480px;aspect-ratio:480/280;margin:14px 0 6px}.rep .pie.pie-lab,.rep svg.pie.pie-lab{max-width:100%}@media(min-width:900px){.rep{grid-template-columns:minmax(0,360px) minmax(0,1fr)}}")
open(p,"w",encoding="utf-8").write(s);print("ok")
