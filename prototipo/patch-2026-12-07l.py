# Paleta "Bosque al alba" (Artemisa + Atenea + Hécate + Eos), elegida por Matias el 2026-12-07.
import sys
p=sys.argv[1] if len(sys.argv)>1 else 'template.html'
s=open(p,encoding='utf-8').read()
R=[
(':root{color-scheme:light dark;--bg:light-dark(#F7F2EA,#16191f);--card:light-dark(#fff,#1f232b);--soft:light-dark(#F1E8DC,#272c35);--ink:light-dark(#1F2A44,#ece6dc);--mute:light-dark(#6B5E50,#b3a796);--line:light-dark(#E7DCCD,#363c47);--dash:light-dark(#CDB79E,#5a5146);--logo:light-dark(#1F2A44,#e9dfcf);--pri:light-dark(#1F2A44,#c9d2e6);--cta:#B5573A;--ctah:#9A4730;--ok:light-dark(#2F7D63,#86d0b5);',
 ':root{color-scheme:light dark;--bg:light-dark(#F6F1E7,#14141A);--card:light-dark(#fff,#1E1E26);--soft:light-dark(#EEE7D9,#26262F);--ink:light-dark(#241F2E,#ECE8F0);--mute:light-dark(#5E574F,#B3ADB8);--line:light-dark(#E3DBCB,#34343F);--dash:light-dark(#C9BBA3,#55525E);--logo:light-dark(#241F2E,#E6E1EC);--pri:light-dark(#241F2E,#C9D6CE);--cta:#2F5D46;--ctah:#244A37;--ok:light-dark(#3C7A4E,#8FCB9E);',1),
('--c0:#B5573A;--c1:#6CC1A2;--c2:#2B3A5E;--c3:#E2B23A;--c4:#E0873A;--miss:light-dark(#EFE5D8,#2b2f37)','--c0:#2F5D46;--c1:#E0877E;--c2:#5B3A75;--c3:#B07D3B;--c4:#E39B36;--miss:light-dark(#ECE4D6,#2A2A33)',1),
(':root{--c5:#8A6A4F}',':root{--c5:#7F8F4E}',1),
('const PAL=["#B5573A","#6CC1A2","#2B3A5E","#E2B23A","#E0873A","#8A6A4F"];','const PAL=["#2F5D46","#E0877E","#5B3A75","#B07D3B","#E39B36","#7F8F4E"];',1),
('c:"#F1E8DC"}','c:"#EEE7D9"}',1),
('const cols=["#E0873A","#6CC1A2","#E2B23A","#B5573A","#2B3A5E"]','const cols=["#E39B36","#E0877E","#B07D3B","#2F5D46","#5B3A75"]',1),
('{id:"tm",name:"TalentMatch",welcome:"¿Quién encaja mejor en tu equipo?",cta:"#B5573A",ink:"#1F2A44",acc:"#6CC1A2",bg:"#F7F2EA"','{id:"tm",name:"TalentMatch",welcome:"¿Quién encaja mejor en tu equipo?",cta:"#2F5D46",ink:"#241F2E",acc:"#E0877E",bg:"#F6F1E7"',1),
('set("--logo",`light-dark(${o.ink},#e9dfcf)`);set("--pri",`light-dark(${o.ink},#c9d2e6)`);set("--bg",`light-dark(${o.bg},#16191f)`);','set("--logo",`light-dark(${o.ink},#E6E1EC)`);set("--pri",`light-dark(${o.ink},#C9D6CE)`);set("--bg",`light-dark(${o.bg},#14141A)`);',1),
('<stop offset="0" stop-color="#2B3A5E"/><stop offset="1" stop-color="#2B3A5E"/>','<stop offset="0" stop-color="#2F5D46"/><stop offset="1" stop-color="#2F5D46"/>',1),
('<stop offset="0" stop-color="#6CC1A2"/><stop offset="1" stop-color="#6CC1A2"/>','<stop offset="0" stop-color="#E0877E"/><stop offset="1" stop-color="#E0877E"/>',1),
('<rect x="27" y="6" width="20" height="8" rx="3" fill="#E0873A"/>','<rect x="27" y="6" width="20" height="8" rx="3" fill="#E39B36"/>',1),
('stroke="#2B3A5E" stroke-width="6"','stroke="#241F2E" stroke-width="6"',2),
('.face .ey{fill:#1F2A44}','.face .ey{fill:#241F2E}',1),
('.face path{fill:none;stroke:#1F2A44;','.face path{fill:none;stroke:#241F2E;',1),
('fill="#F2C94C" stroke="#1F2A44"','fill="#F2C94C" stroke="#241F2E"',1),
('fill="#1F2A44"/><circle class="pup" cx="46" cy="31" r="2.2" fill="#1F2A44"/>','fill="#241F2E"/><circle class="pup" cx="46" cy="31" r="2.2" fill="#241F2E"/>',1),
('r="2.6" fill="#E0873A"','r="2.6" fill="#E0877E"',2),
('var(--ink,#1F2A44)','var(--ink,#241F2E)',1),
]
for a,b,n in R:
    c=s.count(a)
    if c!=n: sys.exit(f'esperaba {n}, encontré {c}: {a[:70]}')
    s=s.replace(a,b)
open(p,'w',encoding='utf-8').write(s)
print('ok')
