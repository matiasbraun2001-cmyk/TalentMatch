# 16/12 (m): la tabla de candidatos se achica sola (misma tabla) cuando hay poco ancho: sin columnas fijas pegadas ni cortes
import sys
p=sys.argv[1];s=open(p).read()
css='''/* 16/12 (m): tabla que se adapta al ancho disponible */
#compare{container-type:inline-size;container-name:cmp}
@container cmp (max-width:900px){
#compare .board th:last-child,#compare .board td:last-child,#compare .board th:nth-last-child(2),#compare .board td:nth-last-child(2){position:static;width:auto;min-width:0;box-shadow:none}
#compare .board td[data-l=Candidato],#compare .board th:nth-child(2){max-width:170px}
#compare .board th,#compare .board td{padding-left:6px;padding-right:6px;font-size:13px}
#compare .board th.rc:nth-child(n+6),#compare .board td.rc:nth-child(n+6){display:none}
#compare .board td select{min-width:0;max-width:150px;font-size:13px}
#compare .board td .racts,#compare .board td[data-l=Candidato] .row{flex-wrap:wrap}
}
@container cmp (max-width:640px){
#compare .board th.rc,#compare .board td.rc{display:none}
}
'''
i=s.rindex('</style>',0,s.index('<script'));s=s[:i]+css+s[i:]
open(p,'w').write(s)
