"""Build the descriptive ARIZ route; detailed steps remain in references/ariz.md."""
from pathlib import Path
import xml.etree.ElementTree as ET
from build_visuals import NS, elem

ROOT=Path(__file__).resolve().parents[1]
DEST=ROOT/'skills/triz/assets'


def main():
    # Vertical route; right-side exits preserve the three early answer checkpoints.
    nodes=[
      ('Start','startEvent','ARIZ task',382,30,36,36),
      ('P1','task','1.1–1.7\nBuild model; check standards',300,110,200,80),
      ('G1','exclusiveGateway','Concept at 1.7?',375,235,50,50),
      ('P2','task','2.1–2.3\nZone, time, resources',300,335,200,80),
      ('P3','task','3.1–3.6\nPhysical task; check standards',300,460,200,80),
      ('G3','exclusiveGateway','Concept at 3.6?',375,585,50,50),
      ('P4','task','4.1–4.7\nMobilise resources',300,685,200,80),
      ('G4','exclusiveGateway','Concept after 4.7?',375,810,50,50),
      ('P5','task','5.1–5.4\nConsult local knowledge fund',300,910,200,80),
      ('G6','exclusiveGateway','Physical answer?',375,1035,50,50),
      ('Realise','task','6.1\nDraw technical concept',300,1135,200,80),
      ('P7','task','7.1–7.2\nSimplify; challenge answer',300,1270,200,80),
      ('G7','exclusiveGateway','Quality checks pass?',375,1395,50,50),
      ('Pending','task','Keep 7.2 blocked; plan evidence',680,1380,200,80),
      ('Evidence','task','7.3–7.4\nPatent evidence; remaining tasks',300,1495,200,80),
      ('P8','task','8.1–8.3\nSupersystem; transfer',300,1620,200,80),
      ('P9','task','9.1–9.2\nAudit route; record learning',300,1745,200,80),
      ('End','endEvent','Record reviewed; list blockers',382,1880,36,36),
      ('Reframe','task','6.2–6.4\nSplit tasks / switch conflict / widen system',1020,1020,220,90),
      ('Restart','exclusiveGateway','Next justified revision?',1105,1170,50,50),
      ('P1Alternative','task','1.4–1.7\nOther conflict; rebuild model',1020,685,220,80),
      ('Unresolved','endEvent','Unresolved; evidence needed',1420,1177,36,36),
    ]
    flows=[]
    def flow(a,b,label,points): flows.append((a,b,label,points))
    for a,b,ya,yb in [('Start','P1',66,110),('P1','G1',190,235),('G1','P2',285,335),
      ('P2','P3',415,460),('P3','G3',540,585),('G3','P4',635,685),('P4','G4',765,810),
      ('G4','P5',860,910),('P5','G6',990,1035),('G6','Realise',1085,1135),
      ('Realise','P7',1215,1270),('P7','G7',1350,1395),('G7','Evidence',1445,1495),
      ('Evidence','P8',1575,1620),('P8','P9',1700,1745),('P9','End',1825,1880)]:
        flow(a,b,'No' if a in ['G1','G3','G4'] else 'Yes' if a in ['G6','G7'] else '',[(400,ya),(400,yb)])
    flow('G1','P7','Yes; optional further analysis',[(425,260),(680,260),(680,1290),(500,1290)])
    flow('G3','P7','Yes; optional further analysis',[(425,610),(780,610),(780,1310),(500,1310)])
    flow('G4','P7','Yes',[(425,835),(880,835),(880,1330),(500,1330)])
    flow('G6','Reframe','No',[(425,1060),(980,1060),(980,1065),(1020,1065)])
    flow('Reframe','Restart','',[(1130,1110),(1130,1170)])
    flow('Restart','P1','Split / wider boundary',[(1130,1220),(1130,1260),(1320,1260),(1320,150),(500,150)])
    flow('Restart','P1Alternative','Other conflict',[(1105,1195),(980,1195),(980,725),(1020,725)])
    flow('P1Alternative','P2','',[(1130,685),(1130,375),(500,375)])
    flow('Restart','Unresolved','No useful revision',[(1155,1195),(1420,1195)])
    flow('G7','P1','Failed; return to 1.1',[(375,1420),(140,1420),(140,150),(300,150)])
    flow('G7','Pending','Unknown',[(425,1420),(680,1420)])
    flow('Pending','Evidence','Planning only',[(780,1460),(780,1535),(500,1535)])
    root=ET.Element('{'+NS['bpmn']+'}definitions',{'id':'Definitions_ARIZ','targetNamespace':'https://github.com/kda7889/triz/ariz'})
    process=elem(root,'bpmn:process',{'id':'Process_ARIZ','name':'ARIZ-85C working route','isExecutable':'false'})
    elem(process,'bpmn:documentation',value='Descriptive implementation of the numbered ARIZ route, not the original publication or an executable workflow. See ../references/ariz.md for all 40 steps and the record. Early exits require a concrete technical concept. Step 7.3 remains blocked without patent evidence; End means record reviewed, not novelty or performance proved. Revisions invalidate dependent results. This detailed map supports Model/Options in models/problem-solving.*.bpmn.')
    defaults={'G1':'P2','G3':'P4','G4':'P5','G6':'Reframe','G7':'Pending','Restart':'Unresolved'}
    for id,kind,name,x,y,w,h in nodes:
        attrs={'id':id,'name':name}
        if id in defaults: attrs['default']=f'Flow_{id}_{defaults[id]}'
        node=elem(process,'bpmn:'+kind,attrs)
        if id in ['P7','Evidence','End']:
            elem(node,'bpmn:documentation',value='Unknown empirical or patent evidence stays blocked in the ledger. A concept or reviewed record is not validated implementation.')
        for a,b,_,_ in flows:
            if b==id: elem(node,'bpmn:incoming',value=f'Flow_{a}_{b}')
            if a==id: elem(node,'bpmn:outgoing',value=f'Flow_{a}_{b}')
    for a,b,label,_ in flows: elem(process,'bpmn:sequenceFlow',{'id':f'Flow_{a}_{b}','sourceRef':a,'targetRef':b,'name':label})
    diagram=elem(root,'bpmndi:BPMNDiagram',{'id':'Diagram_ARIZ'})
    plane=elem(diagram,'bpmndi:BPMNPlane',{'id':'Plane_ARIZ','bpmnElement':'Process_ARIZ'})
    for id,kind,name,x,y,w,h in nodes:
        shape=elem(plane,'bpmndi:BPMNShape',{'id':id+'_di','bpmnElement':id,**({'isMarkerVisible':'true'} if kind=='exclusiveGateway' else {})})
        elem(shape,'dc:Bounds',dict(x=str(x),y=str(y),width=str(w),height=str(h)))
        if kind!='task':
            label=elem(shape,'bpmndi:BPMNLabel')
            elem(label,'dc:Bounds',dict(x=str(x-185 if kind=='exclusiveGateway' else x-50),y=str(y+8 if kind=='exclusiveGateway' else y+h+10),width='165',height='42'))
    for a,b,label,points in flows:
        edge=elem(plane,'bpmndi:BPMNEdge',{'id':f'Flow_{a}_{b}_di','bpmnElement':f'Flow_{a}_{b}'})
        for x,y in points: elem(edge,'di:waypoint',{'x':str(x),'y':str(y)})
        if label:
            lab=elem(edge,'bpmndi:BPMNLabel');x,y=points[0]
            # Long return labels sit beside their vertical tracks, clear of nodes.
            lx,ly=(1325,1120) if (a,b)==('Restart','P1') else (985,930) if (a,b)==('Restart','P1Alternative') else (145,1380) if a=='G7' and b=='P1' else (x+15,y+8)
            elem(lab,'dc:Bounds',dict(x=str(lx),y=str(ly),width='180',height='38'))
    DEST.mkdir(exist_ok=True)
    ET.indent(root,space='  ')
    ET.ElementTree(root).write(DEST/'ariz.bpmn',encoding='utf-8',xml_declaration=True)
    print('Built descriptive ARIZ model.')


if __name__=='__main__': main()
