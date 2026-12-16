# Logo NUVORA 9/12/2026 (opcion T, mezcla suave, Sora). Redibujado en vector a partir de la imagen aprobada por Matias.
# Uso: python3 generar.py <ruta a Sora SemiBold 600 .ttf> <carpeta de salida>
# El nombre se convierte a trazos (Sora, licencia OFL), así no depende de la fuente instalada.
import sys, json
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

COL = {
 "claro": {"bg":"#F4EEE3","arco":"#0F4D47","oro":"#7D5F27","luz":"#D4AF7C","nombre":"#0F4D47"},
 "oscuro":{"bg":"#0E1226","arco":"#C9AE84","oro":"#7C9CFF","luz":"#7C9CFF","nombre":"#F7F4EE"},
}
# Medidas tomadas de la imagen original (px de la imagen de 1260 de ancho)
SYM_VB = (110, 274, 266, 240)          # x, y, ancho, alto del símbolo completo
SIMPLE_VB = (156, 286, 174, 210)       # símbolo simple (sin rayitas)

def sym_full(arco, oro, luz):
    return (f'<path d="M164.5 491V372a78 78 0 0 1 156 0v119" fill="none" stroke="{arco}" stroke-width="32"/>'
            f'<path d="M242.5 476V352" stroke="{luz}" stroke-width="7.5"/>'
            f'<path d="M242.5 312L261 354H224z" fill="{oro}"/>'
            f'<g stroke="{oro}" stroke-linecap="round" stroke-width="7"><path d="M117 417l26-9M368 417l-26-9M177 486l12-21M308 486l-12-21"/>'
            f'<path d="M242.5 478v26" stroke-width="9"/></g>'
            f'<path d="M242.5 479L225 509M242.5 479L260 509" stroke="{oro}" stroke-width="4"/>')

def sym_simple(arco, oro):
    return (f'<path d="M164.5 492V372a78 78 0 0 1 156 0v120" fill="none" stroke="{arco}" stroke-width="34"/>'
            f'<path d="M242.5 482V348" stroke="{oro}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="M242.5 304L268 356H217z" fill="{oro}" stroke="{oro}" stroke-width="4" stroke-linejoin="round"/>')

def wordmark(ttf):
    f = TTFont(ttf); gs = f.getGlyphSet(); cmap = f.getBestCmap(); glyf = f["glyf"]
    s = 98/687; base = 424.5
    left = {"N":500,"U":623,"V":726,"O":834,"R":961,"A":1056}
    out = []
    for ch in "NUVORA":
        gn = cmap[ord(ch)]; g = glyf[gn]
        pen = SVGPathPen(gs, ntos=lambda v: ("%.1f" % v).rstrip("0").rstrip("."))
        tx = left[ch] - g.xMin*s
        gs[gn].draw(TransformPen(pen, (s, 0, 0, -s, tx, base)))
        out.append(pen.getCommands())
    return "".join(out)
WM_VB = (494, 314, 672, 118)

def svg(vb, body, label=None, bg=None):
    x,y,w,h = vb
    r = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    a = f' role="img" aria-label="{label}"' if label else ' aria-hidden="true"'
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}"{a}>{r}{body}</svg>\n'

def main(ttf, out):
    import os; os.makedirs(out, exist_ok=True)
    wm = wordmark(ttf)
    for modo, c in COL.items():
        full = sym_full(c["arco"], c["oro"], c["luz"]); simple = sym_simple(c["arco"], c["oro"])
        open(f"{out}/nuvora-simbolo-{modo}.svg","w").write(svg(SYM_VB, full, "NUVORA"))
        open(f"{out}/nuvora-simbolo-simple-{modo}.svg","w").write(svg(SIMPLE_VB, simple, "NUVORA"))
        open(f"{out}/nuvora-horizontal-{modo}.svg","w").write(svg((90,250,1100,290), full+f'<path d="{wm}" fill="{c["nombre"]}"/>', "NUVORA"))
        open(f"{out}/nuvora-horizontal-{modo}-con-fondo.svg","w").write(svg((0,0,1260,750), full+f'<path d="{wm}" fill="{c["nombre"]}"/>', "NUVORA", c["bg"]))
        # ícono de app: símbolo simple sobre cuadrado redondeado
        ic = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512" role="img" aria-label="NUVORA">'
              f'<rect width="512" height="512" rx="112" fill="{c["bg"]}"/>'
              f'<g transform="translate(256 262) scale(1.75) translate(-242.5 -391)">{simple}</g></svg>\n')
        open(f"{out}/nuvora-icono-app-{modo}.svg","w").write(ic)
    # favicon adaptativo (cambia solo con el modo del sistema)
    cl, os_ = COL["claro"], COL["oscuro"]
    fav = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{" ".join(map(str,SIMPLE_VB))}">'
           f'<style>.a{{stroke:{cl["arco"]}}}.o{{fill:{cl["oro"]};stroke:{cl["oro"]}}}'
           f'@media(prefers-color-scheme:dark){{.a{{stroke:{os_["arco"]}}}.o{{fill:{os_["oro"]};stroke:{os_["oro"]}}}}}</style>'
           f'<path class="a" d="M164.5 492V372a78 78 0 0 1 156 0v120" fill="none" stroke-width="34"/>'
           f'<path class="o" d="M242.5 482V348" stroke-width="15" stroke-linecap="round"/>'
           f'<path class="o" d="M242.5 304L268 356H217z" stroke-width="4" stroke-linejoin="round"/></svg>\n')
    open(f"{out}/favicon.svg","w").write(fav)
    json.dump({"wordmark_path": wm, "wordmark_viewbox": WM_VB, "simbolo_viewbox": SYM_VB, "simple_viewbox": SIMPLE_VB,
               "colores": COL}, open(f"{out}/datos.json","w"), indent=1)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
