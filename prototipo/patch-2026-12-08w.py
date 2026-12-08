# Calibración: cada área se muestra como nota del 1 al 10 (10 x proporción, mínimo 1, de a 0,5)
import sys,re
p=sys.argv[1];s=open(p,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    c=s.count(a);assert c==n,(a[:60],c);s=s.replace(a,b)
# helper global
rep("const ST_V={acreditada:1,declarada:.85,parcial:.5};",
"const ST_V={acreditada:1,declarada:.85,parcial:.5};\n/* Escala 1 a 10 (calibración 2026-12-08): 10 x la proporción del área, mínimo 1, de a medio punto. */\nconst nota10=s=>Math.max(1,Math.round(Math.max(0,Math.min(1,s))*20)/2);\nconst n10=s=>nota10(s).toLocaleString(\"es-AR\")+\"/10\";\nconst notaTot=t=>(Math.max(10,Math.min(100,t))/10).toLocaleString(\"es-AR\",{maximumFractionDigits:1});")
rep("</b> ${pct(x.a.score)}","</b> ${n10(x.a.score)}",2)
rep("<output>${pct(a.score)}</output>","<output>${n10(a.score)}</output>")
rep("\">${pct(rs[i].areas[c.id].score)}</span>","\">${n10(rs[i].areas[c.id].score)}</span>")
rep("\">${pct(rs[i].areas.tec.score)}</span>","\">${n10(rs[i].areas.tec.score)}</span>")
rep("\">${pct(rs[i].areas.apt.score)}</span>","\">${n10(rs[i].areas.apt.score)}</span>")
rep("<span class=\"muted\">${pct(a.score)}</span></h4>","<span class=\"muted\">${n10(a.score)}</span></h4>")
rep("<td data-l=\"Total\"><b>${rs[i].total}</b></td>","<td data-l=\"Total\"><b>${rs[i].total}</b> <span class=\"muted\">(${notaTot(rs[i].total)}/10)</span></td>")
# PDF
rep("(${Math.round(r.areas[k.id].score*100)}% del área)","(${nota10(r.areas[k.id].score).toString().replace(\".\",\",\")}/10 en el área)")
rep("P.bar(k.short,a.score,PAL[n],Math.round(a.score*100)+\"%\")","P.bar(k.short,a.score,PAL[n],nota10(a.score).toString().replace(\".\",\",\")+\"/10\")")
# gancho de prueba
rep("window.__tmCands=()=>cands;","window.__tmCands=()=>cands;\nwindow.__tmRank=()=>cands.map(c=>{const r=analyze(c,search,W);return{name:r.name,total:r.total,areas:Object.fromEntries(Object.entries(r.areas).map(([k,v])=>[k,+v.score.toFixed(3)]))}});")
open(p,"w",encoding="utf-8").write(s);print("ok")

# --- Calibración contra la evaluación manual (criterios de RR. HH.) ---
s=open(p,encoding="utf-8").read()
# 2) Experiencia por tipo: desarrollo formal hasta 10, área vecina hasta 6, freelance/voluntariado/código abierto/práctica hasta 5; alta rotación hasta 4
rep("function years(text){","""function expCal(text,target,area){
 const n=norm(text);const lines=n.split(/\\n/);let on=false,sec=[];
 const H=/^\\s*(educacion|formacion|estudios|cursos|certificaciones|habilidades|conocimientos|proyectos|idiomas|aptitudes|sobre mi|perfil|referencias)\\b/;
 for(const l of lines){if(/^\\s*experiencia\\b/.test(l)&&l.trim().length<40){on=true;continue}if(on&&H.test(l)&&l.trim().length<45)on=false;if(on)sec.push(l)}
 const t=sec.join("\\n");if(!t)return null;const now=new Date(),cur=now.getFullYear()*12+now.getMonth();
 const R=/(?:\\b(ene|feb|mar|abr|may|jun|jul|ago|sep|set|oct|nov|dic)[a-z]*\\.?\\s+)?((?:19|20)\\d{2})\\s*(?:-|a|al|hasta)\\s*(?:(ene|feb|mar|abr|may|jun|jul|ago|sep|set|oct|nov|dic)[a-z]*\\.?\\s+)?((?:19|20)\\d{2}|actualidad|presente|hoy|actual)(\\s*\\((\\d+)\\s*mes)?/g;
 const sis=area==="sis";const by={dev:0,vec:0,inf:0};let cortos=0,jobs=0;
 for(const m of t.matchAll(R)){const a=+m[2]*12+(m[1]?MON[m[1]]:0);const b=/\\d/.test(m[4])?+m[4]*12+(m[3]?MON[m[3]]:0):cur;let mo=m[6]?+m[6]:Math.max(0,b-a);if(!mo&&b===a)mo=6;
  const head=t.slice(Math.max(0,m.index-200),m.index).split("\\n").slice(-2).join(" ");jobs++;if(mo<12)cortos++;
  const k=/freelance|independiente|voluntari|ad honorem|contribuidor|codigo abierto|open source|mentor|pasant|practica|becari/.test(head)?"inf":sis&&/soporte|mesa de ayuda|help ?desk|tecnic[oa] de|tester|\\bqa\\b|calidad/.test(head)?"vec":"dev";by[k]+=mo/12}
 if(!jobs)return null;const tg=Math.max(1,target||2);const CAP={dev:1,vec:.6,inf:.5};
 let sc=Math.max(...Object.keys(by).map(k=>Math.min(CAP[k],by[k]/tg)));const rot=cortos>=3;if(rot)sc=Math.min(sc,.4);
 return{score:sc,rot,tipo:Object.keys(by).sort((x,y)=>by[y]-by[x])[0]}}
function years(text){""")
rep("if(c.id===\"exp\"){const y=years(cv.text);const s=Math.min(1,y/search.target);res.years=y;res.areas.exp={score:s,matched:[],missing:[],extra:[],states:[]};continue}",
"if(c.id===\"exp\"){const y=years(cv.text);const ec=expCal(cv.text,search.target,search.area||\"gen\");const s=ec?ec.score:Math.min(1,y/search.target);res.years=y;res.expRot=!!ec?.rot;res.expTipo=ec?.tipo||\"\";res.areas.exp={score:s,matched:[],missing:ec?.rot?[\"Varios trabajos de menos de un año\"]:[],extra:[],states:[]};continue}")
rep('<h3 style="margin-top:16px">Por área</h3>','<h3 style="margin-top:16px">Por área</h3><p class="muted" style="margin:2px 0 8px">Nota de 1 a 10: 10 es todo lo que pide la búsqueda, con evidencia en trabajos o proyectos; 1 es sin evidencia. Las blandas llegan hasta 4 hasta que se prueben en la entrevista.</p>')
open(p,"w",encoding="utf-8").write(s);print("ok calibración")
