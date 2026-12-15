import sys,re
f=sys.argv[1];s=open(f,encoding="utf-8").read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
# columnas de requisitos en "Candidatos de esta búsqueda"
rep('main=order.filter(i=>fi[i].g==="ok"||fi[i].g==="conf");',
    'main=order.filter(i=>fi[i].g==="ok"||fi[i].g==="conf");const rowsRef=main.length?fi[main[0]].rows:[];const cols=rowsRef.map((r,k)=>k).sort((a,b)=>(rowsRef[b].ex-rowsRef[a].ex)||a-b).slice(0,6);')
rep('<th>Candidato</th><th>Resultado</th><th>Estado</th></tr></thead>',
    '<th>Candidato y evidencia</th>${cols.map(k=>`<th class="rc">${esc(rowsRef[k].label)}<small class="hx">${rowsRef[k].ex?"Excluyente":"No excluyente"}</small></th>`).join("")}<th>Resultado</th><th>Estado</th></tr></thead>')
rep('<small class="why">${esc(motivo(f))}','${evOf(cands[i],f,cols)}<small class="why">${esc(motivo(f))}')
rep('</td><td data-l="Resultado">${encB(f)}','</td>${cols.map(k=>`<td class="rc" data-l="${esc(rowsRef[k].label)}">${cellSym(f.rows[k])}</td>`).join("")}<td data-l="Resultado">${encB(f)}')
rep('<tr id="fempty" hidden><td colspan="12" class="muted"></td></tr></tbody></table></div>`;','<tr id="fempty" hidden><td colspan="14" class="muted"></td></tr></tbody></table></div>${rowsRef.length>cols.length?`<p class="muted" style="margin:6px 0 0;font-size:13px">Mostrando ${cols.length} de ${rowsRef.length} requisitos (primero los excluyentes). Tocá Comparar para verlos todos.</p>`:""}`;')
rep('function cmpOpen(){','''const cellSym=r=>!r?"–":r.st==="ok"?'<span class="ok">✓</span>':r.st==="no"?'<span class="no">✗</span>':'<span class="cf">a confirmar</span>';
function evOf(c,f,cols){for(const k of cols){const r=f.rows[k];if(r&&r.st!=="no"&&r.q){const l=cvLine(c,r.q);if(l)return `<small class="ev">Evidencia: “${esc(l)}”</small>`}}return ""}
function cmpOpen(){''')
# Comparar: palabras en vez de símbolos
rep('''const ic=r.st==="ok"?'<span class="ok">✓</span>':r.st==="no"?'<span class="no">✗</span>':'<span class="cf">a confirmar</span>';''',
    '''const ic=r.st==="ok"?'<span class="wd ok">Cumple</span>':r.st==="no"?'<span class="wd no">Falta</span>':'<span class="wd cf">A confirmar</span>';''')
CSS='''
#compare .board td.rc,#compare .board th.rc{text-align:center}.board td.rc{white-space:nowrap}
.board .ok{color:#0F6B4F;font-weight:800}.board .no{color:#B3261E;font-weight:800}.board .cf{background:#F3E3B3;border-radius:99px;padding:2px 8px;font-size:12px;color:#6b5311}
.board th small.hx{display:block;color:var(--cta);font-size:11px;font-weight:700}.board .ev{background:var(--bg);border-radius:8px;padding:3px 8px;margin-top:4px;font-size:12px}
.cmpt .wd{display:inline-block;border-radius:99px;padding:2px 10px;font-size:12.5px;font-weight:700}
.cmpt .wd.ok{background:#D7EBE3;color:#0F4C45}.cmpt .wd.no{background:#F2D9D5;color:#8a2a22}.cmpt .wd.cf{background:#F3E3B3;color:#6b5311}
'''
i=s.rindex('</style>');s=s[:i]+CSS+s[i:]
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 03:10',s)
open(f,"w",encoding="utf-8").write(s)
