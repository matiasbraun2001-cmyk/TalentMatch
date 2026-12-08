# Chispa se puede arrastrar con el mouse o con el dedo (Matias, 2026-12-08). Recuerda el lugar.
# Un toque sin mover sigue abriendo su ayuda. Uso: python3 patch-2026-12-08ae.py template.html [...]
import sys
CSS=r'''
/* ===== Chispa se arrastra (2026-12-08ae) ===== */
#cbody{touch-action:none;cursor:grab}
.mascot.nvdrag{transition:none}.mascot.nvdrag #cbody{cursor:grabbing}.mascot.nvdrag .cbody svg{transform:scale(1.08) rotate(-4deg)}
.mascot.nvmoved{right:auto!important;bottom:auto!important}
.mascot.nvmoved.nvizq{flex-direction:row-reverse}.mascot.nvmoved:not(.nvizq){flex-direction:row}
'''
JS=r'''
/* ===== Chispa se arrastra con el mouse o el dedo (2026-12-08ae) ===== */
(function(){const m=$("chispa"),b=$("cbody");if(!m||!b)return;let st=null,moved=false;
 const place=(x,y)=>{const w=b.offsetWidth,h=b.offsetHeight,izq=x<innerWidth/2;m.classList.add("nvmoved");m.classList.toggle("nvizq",izq);
  x=Math.max(8,Math.min(innerWidth-w-8,x));y=Math.max(8,Math.min(innerHeight-h-8,y));
  const bw=m.offsetWidth-w;m.style.top=(y-(m.offsetHeight-h))+"px";m.style.left=(izq?x:x-bw)+"px";m.style.bottom="auto";return{x,y}};
 const saved=ls.get("tm-chispa-pos");if(saved&&typeof saved.x==="number")requestAnimationFrame(()=>place(saved.x*innerWidth,saved.y*innerHeight));
 b.addEventListener("pointerdown",e=>{if(e.button>0)return;const r=b.getBoundingClientRect();st={dx:e.clientX-r.left,dy:e.clientY-r.top,x0:e.clientX,y0:e.clientY};moved=false;b.setPointerCapture(e.pointerId)});
 b.addEventListener("pointermove",e=>{if(!st)return;if(!moved&&Math.hypot(e.clientX-st.x0,e.clientY-st.y0)<6)return;if(!moved){moved=true;m.classList.add("nvdrag")}place(e.clientX-st.dx,e.clientY-st.dy)});
 const end=e=>{if(!st)return;st=null;if(moved){m.classList.remove("nvdrag");const r=b.getBoundingClientRect();ls.set("tm-chispa-pos",{x:r.left/innerWidth,y:r.top/innerHeight});try{chispaDo("t-squish")}catch{}}};
 b.addEventListener("pointerup",end);b.addEventListener("pointercancel",end);
 b.addEventListener("click",e=>{if(moved){e.stopImmediatePropagation();e.preventDefault();moved=false}},true);
 b.addEventListener("dblclick",()=>{ls.set("tm-chispa-pos",null);m.classList.remove("nvmoved","nvizq");m.style.top=m.style.left="";dispatchEvent(new Event("resize"))});
 addEventListener("resize",()=>{const p=ls.get("tm-chispa-pos");if(p&&m.classList.contains("nvmoved"))place(p.x*innerWidth,p.y*innerHeight)});
})();
'''
for f in sys.argv[1:]:
    s=open(f,encoding='utf-8').read()
    if 'tm-chispa-pos' in s: print(f,'ya tenía ae'); continue
    s=s.replace('</style>',CSS+'</style>',1)
    m=s.rindex('\n}\n</script>');s=s[:m]+'\n'+JS+s[m:]
    open(f,'w',encoding='utf-8').write(s);print(f,'ok')
