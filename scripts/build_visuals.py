"""Build original teaching diagrams and descriptive BPMN models (stdlib only)."""
from pathlib import Path
from html import escape
import textwrap
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
INK, ACCENT, PAPER, MUTED = '#142c38', '#d75a31', '#f5f2eb', '#52636b'


def text(x, y, value, size=22, fill=INK, weight=400):
    return f'<text x="{x}" y="{y}" font-family="Arial, sans-serif" font-size="{size}" font-weight="{weight}" fill="{fill}">{escape(value)}</text>'


def lines(x, y, value, width=28, size=20, fill=INK):
    return ''.join(text(x, y+i*(size+9), row, size, fill) for i,row in enumerate(textwrap.wrap(value,width)))


def svg(name, title, subtitle, body, height=620):
    content = f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="{height}" viewBox="0 0 1200 {height}" role="img" aria-labelledby="title desc"><title id="title">{escape(title)}</title><desc id="desc">{escape(subtitle)}</desc><rect width="1200" height="{height}" fill="{PAPER}"/>'
    content += text(48,56,'TRIZ / DANILA KOLESNIKOV',16,MUTED,600)
    content += text(48,116,title,36,INK,600)+text(48,157,subtitle,19,MUTED)
    content += body+text(48,height-28,'© 2026 Danila Kolesnikov · MIT',14,MUTED)+'</svg>'
    (ROOT/'assets'/f'{name}.svg').write_text(content,encoding='utf8')


def diagrams(lang):
    ru=lang=='ru'
    stages=[('Ситуация','Факты, результат, границы'),('Модель','Функция и противоречие'),('Варианты','Ресурсы и механизм'),('Проверка','Измерение и решение')] if ru else [('Situation','Facts, outcome, boundaries'),('Model','Function and contradiction'),('Concepts','Resources and mechanism'),('Test','Measurement and decision')]
    body=''
    for i,(head,sub) in enumerate(stages):
        x=48+i*285
        body+=f'<rect x="{x}" y="230" width="252" height="200" fill="white"/>'
        body+=text(x+24,270,f'0{i+1}',18,ACCENT,600)+text(x+24,320,head,28,INK,600)+lines(x+24,365,sub,20,20,MUTED)
        if i<3: body+=f'<path d="M{x+258} 328h20m-7-6 7 6-7 6" fill="none" stroke="{INK}" stroke-width="2"/>'
    body+=f'<path d="M1045 448v55H455v-55m-6 8 6-8 6 8" fill="none" stroke="{ACCENT}" stroke-width="2"/>'
    body+=text(545,541,'Не подтвердилось? Пересмотрите модель.' if ru else 'Not supported? Revisit the model.',20,ACCENT)
    svg('method.'+lang,'От ситуации к проверке' if ru else 'From a situation to a test','Сначала понять задачу. Затем искать решение.' if ru else 'Understand the problem before searching for a solution.',body)
    cells=[('Время','Разные состояния на разных этапах'),('Пространство','Разные свойства в разных зонах'),('Условие','Смена состояния по нужному событию'),('Уровень системы','Разные свойства частей и целого')] if ru else [('Time','Different states at different stages'),('Space','Different properties in different areas'),('Condition','Change state when the condition changes'),('System level','Different properties of parts and whole')]
    body=''
    for i,(head,sub) in enumerate(cells):
        x=48+(i%2)*570; y=210+(i//2)*185
        body+=f'<rect x="{x}" y="{y}" width="540" height="155" fill="white"/><rect x="{x}" y="{y}" width="5" height="155" fill="{ACCENT}"/>'
        body+=text(x+28,y+47,head,27,INK,600)+lines(x+28,y+91,sub,40,20,MUTED)
    svg('separation.'+lang,'Где разделить требования?' if ru else 'Where can requirements separate?','Один элемент. Одно свойство. Два требуемых состояния.' if ru else 'One element. One property. Two required states.',body,640)
    cols=['До','Сейчас','После'] if ru else ['Before','Now','After']
    rows=['Надсистема','Система','Подсистема'] if ru else ['Supersystem','System','Subsystem']
    values=[['Подготовить комнату','Место для работы','Вернуть общий порядок'],['Подготовить стол','Выполнить задачу','Освободить поверхность'],['Собрать набор','Использовать инструменты','Убрать набор целиком']] if ru else [['Prepare the room','Space for work','Restore shared order'],['Prepare the desk','Perform the task','Clear the surface'],['Assemble the kit','Use the tools','Store the complete kit']]
    body=''
    for c,col in enumerate(cols): body+=text(240+c*305,219,col,22,INK,600)
    for r,row in enumerate(rows):
        body+=text(48,290+r*105,row,20,MUTED,600)
        for c,value in enumerate(values[r]):
            x=228+c*305;y=244+r*105
            body+=f'<rect x="{x}" y="{y}" width="288" height="90" fill="{INK if r==1 and c==1 else "white"}"/>'
            body+=lines(x+18,y+35,value,23,19,'white' if r==1 and c==1 else INK)
    svg('system-operator.'+lang,'Посмотрите на соседние уровни' if ru else 'Look at the surrounding levels','Учебный пример: стол для работы и хобби.' if ru else 'Teaching example: a desk for work and a hobby.',body,640)


NS={'bpmn':'http://www.omg.org/spec/BPMN/20100524/MODEL','bpmndi':'http://www.omg.org/spec/BPMN/20100524/DI','dc':'http://www.omg.org/spec/DD/20100524/DC','di':'http://www.omg.org/spec/DD/20100524/DI'}
for prefix,uri in NS.items(): ET.register_namespace(prefix,uri)
def elem(parent,tag,attrs=None,value=None):
    prefix,key=tag.split(':'); e=ET.SubElement(parent,'{'+NS[prefix]+'}'+key,attrs or {})
    e.text=value; return e


def bpmn(lang):
    ru=lang=='ru'
    names=['Задача','Определить результат и ограничения','Построить модель задачи','Разработать варианты','Выбрать проверку','Провести проверку','Требования выполнены?','Зафиксировать решение','Решение принято','Пересмотреть модель?','Остановить работу'] if ru else ['Problem','Define outcome and constraints','Build the problem model','Develop alternatives','Select a test','Run the test','Requirements met?','Record the decision','Decision adopted','Revise the model?','Stop work']
    specs=[('Start','startEvent',names[0],100,137,36,36,0),('Frame','task',names[1],190,113,150,84,0),('Model','task',names[2],390,313,150,84,1),('Options','task',names[3],590,313,150,84,1),('Select','task',names[4],790,113,150,84,0),('Test','task',names[5],990,513,150,84,2),('Assess','exclusiveGateway',names[6],1210,530,50,50,2),('Record','task',names[7],1390,113,150,84,0),('End','endEvent',names[8],1600,137,36,36,0),('Revise','exclusiveGateway',names[9],1210,330,50,50,1),('Stop','endEvent',names[10],1420,337,36,36,1)]
    flows=[('Start','Frame','',[(136,155),(190,155)]),('Frame','Model','',[(340,155),(365,155),(365,355),(390,355)]),('Model','Options','',[(540,355),(590,355)]),('Options','Select','',[(740,355),(765,355),(765,155),(790,155)]),('Select','Test','',[(940,155),(965,155),(965,555),(990,555)]),('Test','Assess','',[(1140,555),(1210,555)]),('Assess','Record','Да' if ru else 'Yes',[(1260,555),(1320,555),(1320,155),(1390,155)]),('Record','End','',[(1540,155),(1600,155)]),('Assess','Revise','Нет' if ru else 'No',[(1235,530),(1235,380)]),('Revise','Model','Да' if ru else 'Yes',[(1210,355),(1170,355),(1170,265),(465,265),(465,313)]),('Revise','Stop','Нет' if ru else 'No',[(1260,355),(1420,355)])]
    flows=[(a,b,label,[(1260,555),(1555,555),(1555,235),(1465,235),(1465,197)] if a=='Assess' and b=='Record' else points) for a,b,label,points in flows]
    root=ET.Element('{'+NS['bpmn']+'}definitions',{'id':'Definitions_TRIZ','targetNamespace':'https://github.com/kda7889/triz/models'})
    process=elem(root,'bpmn:process',{'id':'Process_TRIZ','name':'TRIZ problem solving','isExecutable':'false'})
    elem(process,'bpmn:documentation',value='Descriptive learning model, not executable. Sources and method: https://github.com/kda7889/triz . Stable IDs shared by translated views. Owner, analyst and tester may be one person. Decision labels are human judgments, not executable expressions.')
    lanes=elem(process,'bpmn:laneSet',{'id':'Lanes'})
    for i,label in enumerate(['Владелец задачи','Аналитик','Участник проверки'] if ru else ['Problem owner','Analyst','Test participant']):
        lane=elem(lanes,'bpmn:lane',{'id':f'Lane_{i}','name':label})
        for s in specs:
            if s[-1]==i: elem(lane,'bpmn:flowNodeRef',value=s[0])
    for id,kind,name,x,y,w,h,lane in specs:
        attrs={'id':id,'name':name}
        if id=='Assess': attrs['default']='Flow_Assess_Revise'
        if id=='Revise': attrs['default']='Flow_Revise_Stop'
        e=elem(process,'bpmn:'+kind,attrs)
        if id in ['Model','Options']:
            elem(e,'bpmn:documentation',value='For a full ARIZ request use the detailed descriptive map at ../skills/triz/assets/ariz.bpmn and the 40-step route at ../skills/triz/references/ariz.md. The general process remains applicable to simpler methods.')
        for a,b,_,_ in flows:
            if b==id: elem(e,'bpmn:incoming',value=f'Flow_{a}_{b}')
            if a==id: elem(e,'bpmn:outgoing',value=f'Flow_{a}_{b}')
    for a,b,label,points in flows: elem(process,'bpmn:sequenceFlow',{'id':f'Flow_{a}_{b}','sourceRef':a,'targetRef':b,'name':label})
    diagram=elem(root,'bpmndi:BPMNDiagram',{'id':'Diagram_TRIZ'}); plane=elem(diagram,'bpmndi:BPMNPlane',{'id':'Plane_TRIZ','bpmnElement':'Process_TRIZ'})
    for i in range(3):
        shape=elem(plane,'bpmndi:BPMNShape',{'id':f'Lane_{i}_di','bpmnElement':f'Lane_{i}','isHorizontal':'true'})
        elem(shape,'dc:Bounds',dict(x='40',y=str(55+i*200),width='1660',height='200'))
    for id,kind,name,x,y,w,h,lane in specs:
        shape=elem(plane,'bpmndi:BPMNShape',{'id':id+'_di','bpmnElement':id,**({'isMarkerVisible':'true'} if kind=='exclusiveGateway' else {})})
        elem(shape,'dc:Bounds',dict(x=str(x),y=str(y),width=str(w),height=str(h)))
        if kind!='task':
            label=elem(shape,'bpmndi:BPMNLabel'); elem(label,'dc:Bounds',dict(x=str(1070 if id=='Revise' else x-38),y=str(410 if id=='Revise' else y+h+12),width='150' if id=='Revise' else '125',height='42'))
    for a,b,label,points in flows:
        edge=elem(plane,'bpmndi:BPMNEdge',{'id':f'Flow_{a}_{b}_di','bpmnElement':f'Flow_{a}_{b}'})
        for x,y in points: elem(edge,'di:waypoint',{'x':str(x),'y':str(y)})
        if label:
            lab=elem(edge,'bpmndi:BPMNLabel'); x,y=points[0]
            elem(lab,'dc:Bounds',dict(x=str(x-65 if a=='Revise' and b=='Model' else x+10),y=str(y-28),width='45',height='20'))
    ET.indent(root,space='  ')
    ET.ElementTree(root).write(ROOT/'models'/f'problem-solving.{lang}.bpmn',encoding='utf-8',xml_declaration=True)


if __name__=='__main__':
    for d in ['assets','models']: (ROOT/d).mkdir(exist_ok=True)
    for lang in ['ru','en']: diagrams(lang); bpmn(lang)
    print('Built 6 SVG diagrams and 2 descriptive BPMN models.')
