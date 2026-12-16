# 16/12 (l): la tabla de candidatos pasa a tarjetas apiladas cuando el espacio es angosto (ventana chica o panel de Claude), así no se corta
import sys
p=sys.argv[1];s=open(p).read()
css='''/* 16/12 (l): tabla responsive por ancho del contenedor */
#compare{container-type:inline-size;container-name:cmp}
@container cmp (max-width:980px){
#compare .board.stack,#compare .board.stack tbody{display:block}#compare .board.stack thead{display:none}
#compare .board.stack tr{display:grid;grid-template-columns:minmax(0,1fr);padding:12px 0;border-bottom:1px solid var(--line)}
#compare .board.stack td,#compare .board.stack td:last-child,#compare .board.stack td:nth-last-child(2){display:flex;justify-content:space-between;align-items:center;gap:12px;padding:4px 0;border:0;position:static!important;width:auto!important;min-width:0!important;max-width:none!important;box-shadow:none!important;background:none!important;text-align:left;white-space:normal}
#compare .board.stack td::before{content:attr(data-l);color:var(--mute);font-size:13.5px;flex:none}
#compare .board.stack td[data-l=Candidato]{display:block}#compare .board.stack td[data-l=Candidato]::before{display:none}
#compare .board.stack td.ar{display:none}#compare .board.stack td select{max-width:100%}
}
'''
i=s.rindex('</style>',0,s.index('<script'));s=s[:i]+css+s[i:]
open(p,'w').write(s)
