# 15/12 (zb): la fila del tablero ya no tiene columnas Entrevista/Acción (Agendar y Ver informe); solo el aviso. Los CV que no encajan: Ver informe, Ver CV y Borrar (sin Guardar).
import sys
def rep(s,a,b,n=1):
    c=s.count(a); assert c==n,(c,a[:80]); return s.replace(a,b)
for f in sys.argv[1:]:
    s=open(f,encoding="utf-8").read()
    s=rep(s,'<th>Estado</th><th>Entrevista</th><th>Acción</th></tr></thead>','<th>Estado</th></tr></thead>')
    a=s.index('<td data-l="Entrevista"><button type="button" class="linkbtn" data-agendar="${i}">')
    b=s.index('</td></tr>${avisoRow(i,rs[i].name)}',a)
    s=s[:a]+s[b+len('</td>'):]
    s=rep(s,'<button class="cta" type="button" data-csave="${i}">Guardar para futuras búsquedas</button><button class="ghost" type="button" data-cdel="${i}">Borrar</button>`}</span></li>`}','<button class="ghost" type="button" data-cdel="${i}">Borrar</button>`}</span></li>`}')
    open(f,"w",encoding="utf-8").write(s)
