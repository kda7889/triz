"""Validate local references, bilingual coverage and descriptive model integrity."""
from pathlib import Path
import re
import csv
import importlib.util
import xml.etree.ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
NS={'b':'http://www.omg.org/spec/BPMN/20100524/MODEL','d':'http://www.omg.org/spec/BPMN/20100524/DI'}


def main():
    files=[p for folder in ['docs','skills','scripts'] for p in (ROOT/folder).rglob('*.md')]
    files += [ROOT/'README.md',ROOT/'README.en.md']
    for p in files:
        for dest in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',p.read_text(encoding='utf8')):
            if dest.startswith(('https://','http://','#')): continue
            target=(p.parent/dest.split('#')[0]).resolve()
            assert target.is_relative_to(ROOT),f'Outside repository: {p}: {dest}'
            assert target.exists(),f'Broken link: {p}: {dest}'
    headings=[]; models=[]
    for lang in ['ru','en']:
        guide=ROOT/'docs'/f'guide.{lang}.md'
        headings.append(re.findall(r'^## (\d+)\.',guide.read_text(encoding='utf8'),re.M))
        tree=ET.parse(ROOT/'models'/f'problem-solving.{lang}.bpmn')
        process=tree.find('b:process',NS)
        assert process.get('isExecutable')=='false','Teaching model must be descriptive'
        nodes={e.get('id'):e for e in process if e.tag.rsplit('}',1)[-1] in ['task','startEvent','endEvent','exclusiveGateway']}
        flows=process.findall('b:sequenceFlow',NS)
        byid={e.get('id'):e for e in tree.iter() if e.get('id')}
        ids=[e.get('id') for e in tree.iter() if e.get('id')]
        assert len(ids)==len(set(ids)), 'Duplicate XML ID'
        drawn={e.get('bpmnElement') for e in tree.findall('.//d:BPMNShape',NS)+tree.findall('.//d:BPMNEdge',NS)}
        assert set(nodes)|{e.get('id') for e in flows} <= drawn,'Missing diagram information'
        graph={n:[] for n in nodes}
        for flow in flows:
            a,b=flow.get('sourceRef'),flow.get('targetRef');assert a in nodes and b in nodes
            graph[a].append(b)
        def reachable(start):
            seen=set();todo=[start]
            while todo:
                n=todo.pop()
                if n not in seen: seen.add(n);todo.extend(graph[n])
            return seen
        assert reachable('Start')==set(nodes),'Disconnected node'
        for node in nodes:
            assert reachable(node)&{'End','Stop'},'Node cannot reach an end'
            if nodes[node].tag.endswith('exclusiveGateway'):
                default=nodes[node].get('default');assert default in byid
                assert byid[default].get('sourceRef')==node
        assert graph['Assess']==['Record','Revise'] and graph['Revise']==['Model','Stop']
        models.append((set(nodes),[(e.get('sourceRef'),e.get('targetRef')) for e in flows]))
        for suffix in ['svg','png','pdf']: assert (ROOT/'models'/f'problem-solving.{lang}.{suffix}').stat().st_size>0
        assert (ROOT/'docs'/f'guide.{lang}.pdf').stat().st_size>0
    assert headings[0]==headings[1]==[f'{i:02d}' for i in range(1,11)],'Chapter mismatch'
    assert models[0]==models[1],'Translated process differs'
    skill=ROOT/'skills/triz/SKILL.md'
    assert len(skill.read_text(encoding='utf8').splitlines())<500
    assert (ROOT/'LICENSE').read_bytes()==(ROOT/'skills/triz/LICENSE').read_bytes()
    refs=ROOT/'skills/triz/references'
    assert [int(n) for n in re.findall(r'^# IP #(\d+) ',(refs/'principles.md').read_text(encoding='utf8'),re.M)]==list(range(1,41))
    standards=re.findall(r'^### (\d+\.\d+\.\d+) ',(refs/'standards.md').read_text(encoding='utf8'),re.M)
    assert len(standards)==len(set(standards))==76
    assert [sum(s.startswith(str(i)+'.') for s in standards) for i in range(1,6)]==[13,23,6,17,17]
    with (refs/'parameters.csv').open(encoding='utf8',newline='') as stream:
        assert [int(r['Number']) for r in csv.DictReader(stream)]==list(range(1,40))
    with (refs/'matrix.csv').open(encoding='utf8',newline='') as stream:
        rows=list(csv.DictReader(stream))
    pairs=[(int(r['Improving Parameter'][:2]),int(r['Worsening Parameter'][:2])) for r in rows]
    assert len(pairs)==len(set(pairs))==1521
    assert set(pairs)=={(i,j) for i in range(1,40) for j in range(1,40)}
    for row in rows:
        assert all(1<=int(n)<=40 for n in re.findall(r'IP #(\d+)',row['Inventive Principles']))
    spec=importlib.util.spec_from_file_location('matrix_lookup',ROOT/'skills/triz/scripts/matrix_lookup.py')
    lookup=importlib.util.module_from_spec(spec);spec.loader.exec_module(lookup)
    assert lookup.lookup(1,3)['principles']==[15,8,29,34]
    assert lookup.lookup(3,1)['principles']==[8,15,29,34]
    assert lookup.lookup(1,2)['cell_text']=='no preferred inventive principles'
    assert lookup.lookup(1,1)['cell_text']=='see physical contradiction'
    for a,b in [(0,1),(1,40),(-1,2)]:
        try: lookup.lookup(a,b)
        except ValueError: pass
        else: raise AssertionError('Invalid parameter accepted')
    print('PASS: offline references: 40 principles, 39 parameters, 1521 cells, 76 standards; lookup orientation, empty and invalid cells.')
    print(f'PASS: {len(files)} Markdown files; 10 bilingual chapters; 2 matching models; reachability, DI and local links.')


if __name__=='__main__': main()
