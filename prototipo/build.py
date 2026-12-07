import json,sys,re
from pypdf import PdfReader
d='/mnt/project-files/cv-prueba/'
def txt(f):
    t='\n'.join(p.extract_text() for p in PdfReader(d+f).pages)
    t=t.replace('','•').replace('●','•')
    lines=t.split('\n')
    if lines[0].startswith('Documento ficticio'): lines=lines[1:]
    return '\n'.join(lines).strip()
search=txt('Busqueda_Desarrollador_Junior.pdf')
samples=[{'file':f,'text':txt(f)} for f in ['CV_A_Lucia_Ferreyra.pdf','CV_B_Tomas_Quiroga.pdf','CV_C_Valentina_Sosa.pdf','CV_D_Martina_Ibanez.pdf','CV_E_Rodrigo_Paz.pdf']]
h=open('/tmp/tm/template.html').read()
j=lambda o: json.dumps(o,ensure_ascii=False).replace('</','<\\/')
crit=open('/mnt/project-files/criterios-rrhh/criterios.txt').read().split('\nREFERENCIA')[0].strip()
h=h.replace('/*CRIT*/',j(crit)).replace('/*SEARCH*/',j(search)).replace('/*SAMPLES*/',j(samples))
open('/tmp/tm/talentmatch.html','w').write(h)
