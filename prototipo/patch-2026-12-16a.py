# 16/12 (a): modo daltonismo en PC: los verdes fijos de las hojas de estilo pasan a azul con el interruptor
import sys,re,colorsys
p=sys.argv[1];s=open(p).read()
def hx(h):
    h=h.lstrip('#')
    if len(h)==3:h=''.join(c*2 for c in h)
    return tuple(int(h[i:i+2],16)/255 for i in (0,2,4))
def isg(r,g,b):
    h,l,sa=colorsys.rgb_to_hls(r,g,b);h*=360
    return 85<=h<=190 and sa>0.12 and 0.05<l<0.97
def blue(r,g,b):
    h,l,sa=colorsys.rgb_to_hls(r,g,b)
    r2,g2,b2=colorsys.hls_to_rgb(205/360,l,min(1,sa*1.1))
    return '#%02X%02X%02X'%(round(r2*255),round(g2*255),round(b2*255))
names={}  # key -> (name, blue)
def var_for(key,rgb):
    if key not in names:names[key]=("--gcb%d"%len(names),blue(*rgb))
    return names[key][0]
def fix_css(css):
    def hexrep(m):
        rgb=hx(m.group(0))
        if not isg(*rgb):return m.group(0)
        return "var(%s,%s)"%(var_for(m.group(0).upper(),rgb),m.group(0))
    css=re.sub(r'#(?:[0-9a-fA-F]{6}|[0-9a-fA-F]{3})\b',hexrep,css)
    def rgbrep(m):
        r,g,b=[int(m.group(i))/255 for i in (1,2,3)]
        if not isg(r,g,b):return m.group(0)
        a=m.group(4)
        nm=var_for("#%02X%02X%02X"%tuple(int(m.group(i)) for i in (1,2,3)),(r,g,b))
        base="rgb(%s,%s,%s)"%(m.group(1),m.group(2),m.group(3))
        return "color-mix(in srgb,var(%s,%s) %d%%,transparent)"%(nm,base,round(float(a)*100))
    css=re.sub(r'rgba\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*([0-9.]+)\s*\)',rgbrep,css)
    return css
cut=s.index('<script')
head,tail=s[:cut],s[cut:]
parts=re.split(r'(<style[^>]*>|</style>)',head)
out=[];ins=False
for x in parts:
    if x.startswith('<style'):ins=True;out.append(x);continue
    if x=='</style>':ins=False;out.append(x);continue
    out.append(fix_css(x) if ins else x)
s=''.join(out)+tail
rule=':root[data-cb=on]{'+';'.join('%s:%s'%(n,b) for n,b in names.values())+'}\n:root[data-cb=on][data-mode=dark]{'+';'.join('%s:%s'%(n,b) for n,b in names.values())+'}\n'
i=s.rindex('</style>',0,s.index('<script'))
s=s[:i]+'/* 16/12 (a): daltonismo: verdes a azul */\n'+rule+s[i:]
open(p,'w').write(s)
print(len(names),'colores')
