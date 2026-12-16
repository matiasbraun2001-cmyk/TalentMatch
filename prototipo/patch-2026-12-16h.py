# 16/12 (h): la entrada queda solo con el botón de demo (sin correo, contraseña, términos ni roles a la vista)
import sys
p=sys.argv[1];s=open(p).read()
def rep(a,b,n=1):
    global s
    assert s.count(a)==n,(a[:70],s.count(a));s=s.replace(a,b)
rep('<h2 class="nvhola" id="lhead">Hola de nuevo</h2><p class="muted" style="margin:0 0 6px">Entrá para seguir con tus búsquedas.</p>','<h2 class="nvhola" id="lhead">Bienvenida/o a NUVORA</h2><p class="muted" style="margin:0 0 6px">Mirá cómo NUVORA te ayuda a elegir personal.</p>')
rep('▶ Probar demo</button><p class="muted" id="demonote" style="margin:0 0 4px;font-size:13px;text-align:center">Entrás directo como RR. HH., con datos de ejemplo. Sin correo ni contraseña.</p>','▶ Probar demo</button><p class="muted" id="demonote" style="margin:0 0 4px;font-size:13px;text-align:center">Es una demo con datos de ejemplo. Entrás directo, sin registrarte.</p>')
i=s.rindex('</style>',0,s.index('<script'))
s=s[:i]+'''/* 16/12 (h): entrada solo con demo */
#login .demosep,#login label[for=lmail],#login #lmail,#login label[for=lpass],#login .pw,#login label.chk,#login #lgo,#login .demo,#login>p.muted:not(#demonote){display:none!important}
#login #demogo{margin-top:18px!important;min-height:52px;font-size:17px}
'''+s[i:]
open(p,'w').write(s)
