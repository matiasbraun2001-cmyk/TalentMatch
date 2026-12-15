import sys,re
p=sys.argv[1];s=open(p).read()
def rep(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a));s=s.replace(a,b)
css='''/* zzv: desplegables propios (pildoras beige y verde suave, letras oscuras) */
select{color:#1d1d1f!important;border-color:#d6cdb9!important;background-color:#FFFDF8!important}
select:hover{border-color:#b9ad92!important;box-shadow:0 6px 16px -12px rgba(0,0,0,.45)!important}select:focus{border-color:#b9ad92!important;box-shadow:0 0 0 4px rgba(214,205,185,.45)!important}
.fsort{color:#1d1d1f!important}
.ddm{position:fixed;z-index:300;display:flex;flex-direction:column;gap:6px;padding:8px;background:#fff;border:1px solid #e3dfd1;border-radius:22px;box-shadow:0 20px 38px -16px rgba(0,0,0,.45);opacity:0;transform:translateY(-6px) scale(.98);transform-origin:top left;transition:opacity .18s,transform .18s}
.ddm.in{opacity:1;transform:none}
.ddo{font:600 15px Sora,"Atkinson Hyperlegible",sans-serif;color:#1d1d1f;text-align:left;background:#FFFDF8;border:1px solid #e3dfd1;border-radius:999px;padding:10px 18px;cursor:pointer;white-space:nowrap;transition:background .18s,transform .18s,box-shadow .18s,border-color .18s}
.ddo:hover,.ddo:focus-visible{background:#EFE6D2;border-color:#d6c8a6;transform:translateX(4px);box-shadow:0 8px 16px -12px rgba(0,0,0,.5);outline:0}
.ddo.on{background:#E3F3EA;border:1.5px solid #2F8A63;font-weight:700}
.ddo.on::after{content:" ✓";color:#1F7A6E}
@media(prefers-reduced-motion:reduce){.ddm,.ddo{transition:none}.ddo:hover{transform:none}}
'''
rep('@media(prefers-reduced-motion:reduce){.pill,#pool.card{animation:none}',css+'@media(prefers-reduced-motion:reduce){.pill,#pool.card{animation:none}')
js='''/* ===== Desplegables propios (2026-12-15zzv) ===== */
(function(){let m=null,cur=null;
 const close=()=>{if(m){m.remove();m=null}if(cur){cur.removeAttribute("aria-expanded");cur=null}};
 const open=sel=>{close();cur=sel;sel.setAttribute("aria-expanded","true");const r=sel.getBoundingClientRect();m=document.createElement("div");m.className="ddm";m.setAttribute("role","listbox");m.style.minWidth=r.width+"px";
  m.innerHTML=[...sel.options].map((o,i)=>`<button type="button" role="option" class="ddo${o.selected?" on":""}" data-i="${i}">${esc(o.textContent)}</button>`).join("");
  document.body.append(m);const w=m.offsetWidth,h=m.offsetHeight;let x=Math.max(8,Math.min(r.left,innerWidth-w-8)),y=r.bottom+6;if(y+h>innerHeight-8)y=Math.max(8,r.top-h-6);
  m.style.left=x+"px";m.style.top=y+"px";requestAnimationFrame(()=>{if(m)m.classList.add("in")})};
 document.addEventListener("mousedown",e=>{const s=e.target.closest?.("#ford,#ftie");if(s){e.preventDefault();s.focus({preventScroll:true});(m&&cur===s)?close():open(s);return}if(m&&!e.target.closest(".ddm"))close()},true);
 document.addEventListener("keydown",e=>{if(e.key==="Escape"){close();return}const s=e.target.closest?.("#ford,#ftie");if(s&&(e.key==="Enter"||e.key===" "||e.key==="ArrowDown")){e.preventDefault();open(s)}});
 document.addEventListener("click",e=>{const b=e.target.closest?.(".ddo");if(!b||!cur)return;const s=cur;s.selectedIndex=+b.dataset.i;close();s.dispatchEvent(new Event("change",{bubbles:true}))});
 addEventListener("scroll",e=>{if(m&&!(e.target.closest&&e.target.closest(".ddm")))close()},{passive:true,capture:true});addEventListener("resize",close)})();

'''
rep('/* ===== Chispa se arrastra con el mouse o el dedo (2026-12-08ae) ===== */',js+'/* ===== Chispa se arrastra con el mouse o el dedo (2026-12-08ae) ===== */')
s=re.sub(r'Versión 15/12 · \d\d:\d\d','Versión 15/12 · 06:00',s)
open(p,'w').write(s)
