# 16/12 (c): modo oscuro limpio: se sacan los fondos claros y degradés que quedaban de la versión de día
import sys
p=sys.argv[1];s=open(p).read()
css='''/* 16/12 (c): oscuro limpio */
:root[data-mode=dark]{--dt:#3FB68B;--dw:#E6C06A;--dr:#F08A7E}:root[data-mode=dark][data-cb=on]{--dt:#56B4E9;--dr:#F0A05A}
:root[data-mode=dark] #nvside{background:var(--card)}
:root[data-mode=dark] .nvstep.on,:root[data-mode=dark] .nvstep.on.ok{background:color-mix(in srgb,var(--dt) 16%,var(--card))!important;color:var(--ink)}
:root[data-mode=dark] .nvstep:hover{background:color-mix(in srgb,var(--dt) 10%,var(--card))}
:root[data-mode=dark] .chbtn{background:color-mix(in srgb,var(--dt) 12%,var(--card))!important;animation:none!important;color:var(--ink)!important;border-color:color-mix(in srgb,var(--dt) 45%,transparent)!important}
:root[data-mode=dark] #nvside .nvfoot button{background:color-mix(in srgb,var(--dt) 10%,var(--card))!important;color:var(--ink)!important;border-color:color-mix(in srgb,var(--dt) 40%,transparent)!important}
:root[data-mode=dark] #nvside .nvfoot button:hover{background:color-mix(in srgb,var(--dt) 22%,var(--card))!important}
:root[data-mode=dark] #nvside .who{color:var(--ink)}:root[data-mode=dark] #nvside .who #whoami{color:color-mix(in srgb,var(--ink) 82%,transparent)}
:root[data-mode=dark] aside.panel .xbtn,:root[data-mode=dark] #closesearch,:root[data-mode=dark] .mhead .xbtn,:root[data-mode=dark] .cvcard .cvh button[data-cvdl],:root[data-mode=dark] #blindbtn{background:color-mix(in srgb,var(--dt) 12%,var(--card))!important;color:var(--ink)!important;border-color:color-mix(in srgb,var(--dt) 40%,transparent)!important}
:root[data-mode=dark] .resum{background:color-mix(in srgb,var(--dt) 13%,var(--card));border-color:color-mix(in srgb,var(--dt) 40%,transparent);color:var(--ink)}
:root[data-mode=dark] .avt,:root[data-mode=dark] #drop .dzi,:root[data-mode=dark] .lv.hi{background:color-mix(in srgb,var(--dt) 22%,var(--card));color:var(--ink)}
:root[data-mode=dark] .lv.mid,:root[data-mode=dark] .board .cf,:root[data-mode=dark] .cmpt .cf,:root[data-mode=dark] .cmpt .wd.cf{background:color-mix(in srgb,var(--dw) 20%,var(--card));color:var(--dw)}
:root[data-mode=dark] .lv.lo,:root[data-mode=dark] .cmpt .wd.no{background:color-mix(in srgb,var(--dr) 20%,var(--card));color:var(--dr)}
:root[data-mode=dark] .cmpt .wd.ok{background:color-mix(in srgb,var(--dt) 22%,var(--card));color:var(--ink)}
:root[data-mode=dark] .board .no,:root[data-mode=dark] .cmpt .no{color:var(--dr)}
:root[data-mode=dark] .lbar i{background:color-mix(in srgb,var(--ink) 16%,var(--card))}
:root[data-mode=dark] .gsave{background:color-mix(in srgb,var(--dt) 18%,var(--card))!important;color:var(--ink)!important;border-color:color-mix(in srgb,var(--dt) 45%,transparent)!important}
:root[data-mode=dark] .gdel{background:color-mix(in srgb,var(--dr) 16%,var(--card))!important;color:var(--dr)!important;border-color:color-mix(in srgb,var(--dr) 45%,transparent)!important}
:root[data-mode=dark] #drop.on{background:color-mix(in srgb,var(--dt) 18%,var(--card))!important}
'''
i=s.rindex('</style>');s=s[:i]+css+s[i:]
open(p,'w').write(s)
