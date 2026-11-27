"""Check ARIZ coverage, local portability and mandatory process returns."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / 'skills/triz'
NS = {'b': 'http://www.omg.org/spec/BPMN/20100524/MODEL',
      'd': 'http://www.omg.org/spec/BPMN/20100524/DI'}


def main():
    expected = [f'{part}.{step}' for part, count in enumerate([7,3,6,7,4,4,4,3,2], 1)
                for step in range(1, count+1)]
    route = (SKILL/'references/ariz.md').read_text(encoding='utf8')
    ledger = (SKILL/'references/ariz-record.md').read_text(encoding='utf8')
    assert re.findall(r'^### (\d+\.\d+) ', route, re.M) == expected
    assert re.findall(r'^\| (\d+\.\d+) \|', ledger, re.M) == expected
    tables = (SKILL/'references/ariz-tables.md').read_text(encoding='utf8')
    assert re.findall(r'^\| C(\d+) \|', tables, re.M) == list(map(str,range(1,10)))
    assert re.findall(r'^\| T(\d+) \|', tables, re.M) == list(map(str,range(1,12)))
    effects = (SKILL/'references/effects.md').read_text(encoding='utf8')
    assert re.findall(r'^\| E(\d+) \|', effects, re.M) == [f'{i:02}' for i in range(1,33)]
    # A copied skill must not depend on the repository's docs or a private library.
    for file in SKILL.rglob('*.md'):
        for dest in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)', file.read_text(encoding='utf8')):
            if dest.startswith(('https://','http://','#')): continue
            target = (file.parent/dest.split('#')[0]).resolve()
            assert target.is_relative_to(SKILL.resolve()), f'Nonportable link: {file}: {dest}'
            assert target.exists(), f'Missing local dependency: {dest}'
    model = SKILL/'assets/ariz.bpmn'
    assert model.exists(), 'The ARIZ process model is missing'
    tree = ET.parse(model)
    process = tree.find('b:process', NS)
    assert process.get('isExecutable') == 'false'
    nodes = {e.get('id'): e for e in process if e.tag.rsplit('}',1)[-1] in
             ['task','startEvent','endEvent','exclusiveGateway']}
    flows = process.findall('b:sequenceFlow',NS)
    edges = {(f.get('sourceRef'),f.get('targetRef')) for f in flows}
    # These branches prevent silently bypassing model revision and answer checks.
    required = {('G1','P2'),('G1','P7'),('G3','P4'),('G3','P7'),
                ('G4','P5'),('G4','P7'),('G6','Realise'),('Realise','P7'),
                ('G6','Reframe'),('Reframe','Restart'),('Restart','P1'),
                ('Restart','P1Alternative'),('P1Alternative','P2'),
                ('G7','P1'),('G7','Evidence'),('G7','Pending'),('Pending','Evidence'),
                ('Evidence','P8'),('P8','P9'),('P9','End')}
    assert required <= edges, f'Missing required branches: {required-edges}'
    graph = {n:[] for n in nodes}
    for a,b in edges:
        assert a in nodes and b in nodes
        graph[a].append(b)
    def reachable(start):
        seen=set();todo=[start]
        while todo:
            n=todo.pop()
            if n not in seen: seen.add(n);todo.extend(graph[n])
        return seen
    assert reachable('Start') == set(nodes)
    assert all(reachable(n)&{'End','Unresolved'} for n in nodes)
    flowids={f.get('id'):f for f in flows}
    for name,node in nodes.items():
        if node.tag.endswith('exclusiveGateway'):
            assert node.get('default') in flowids
            assert flowids[node.get('default')].get('sourceRef') == name
    drawn={e.get('bpmnElement') for e in tree.findall('.//d:BPMNShape',NS)+tree.findall('.//d:BPMNEdge',NS)}
    assert set(nodes)|set(flowids) <= drawn
    allids=[e.get('id') for e in tree.iter() if e.get('id')]
    assert len(allids)==len(set(allids))
    print('PASS: 40 steps and ledger rows; 9 conflict patterns; 11 transformations; 32 effects; portable references; ARIZ branches and DI.')


if __name__ == '__main__': main()
