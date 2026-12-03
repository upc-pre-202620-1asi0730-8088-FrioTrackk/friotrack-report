from pathlib import Path
from urllib.parse import unquote
import re,json,csv,html,collections,hashlib
import xml.etree.ElementTree as ET

repo=Path(__file__).resolve().parents[1]
text=(repo/'README.md').read_text(encoding='utf-8-sig')
def line(s): return text[:text.index(s)].count('\n')+1
def slug(s):
    s=html.unescape(s).lower()
    s=re.sub(r'<[^>]+>','',s)
    return re.sub(r'[^\w\- ]','',s,flags=re.UNICODE).replace(' ','-')
anchors=set(); counts=collections.Counter()
for heading in re.findall(r'^#{1,6} (.+)$',text,re.M):
    anchor=slug(heading); n=counts[anchor]; counts[anchor]+=1
    anchors.add(anchor+(f'-{n}' if n else ''))
anchors.update(re.findall(r'(?:id|name)=["\']([^"\']+)',text))
broken=[]; local=0
links=re.findall(r'!?\[[^\]]*\]\(([^\s]+?)(?:\s+"[^"]*")?\)',text)
links+=re.findall(r'(?:src|href)=["\']([^"\']+)',text)
pending=()
for raw in links:
    link=html.unescape(raw.strip('<>'))
    if re.match(r'^[a-zA-Z]+:',link):continue
    local+=1
    path,_,anchor=link.partition('#')
    if path and not (repo/unquote(path)).exists():
        if not any(p in path for p in pending): broken.append((raw,'missing local file'))
    elif not path and anchor and unquote(anchor) not in anchors: broken.append((raw,'missing README anchor'))

ch3=text[text.index('# Capítulo III:'):text.index('# Capítulo IV:')]
stories=ch3[ch3.index('## 3.1.'):ch3.index('## 3.2.')]
storyrows=[x for x in stories.splitlines() if re.match(r'\| \*\*(US|TS)\d+',x)]
gherkin=[]
for row in storyrows:
    ident=re.search(r'\*\*((?:US|TS)\d+)\*\*',row)[1]
    scenes=re.split(r'\*\*Escenario \d+:\*\*',row)[1:]
    if len(scenes)<2 or any(not all(word in s.lower() for word in ('dado','cuando','entonces')) for s in scenes): gherkin.append(ident)
sprints={}
for n in (1,2):
    rows=list(csv.DictReader((repo/f'assets/annexes/sprint{n}-backlog.csv').open(encoding='utf-8-sig',newline='')))
    sprints[str(n)]={'tasks':len(rows),'hours':sum(int(x['Estimation (Hours)']) for x in rows),'invalidHours':[x['Task Id'] for x in rows if not 4<=int(x['Estimation (Hours)'])<=8],'invalidStatus':[x['Task Id'] for x in rows if x['Status'] not in ['To Do','In Process','To Review','Done']],'status':dict(collections.Counter(x['Status'] for x in rows))}
results={'localLinksChecked':local,'brokenLinks':broken,'stories':len(storyrows),'scenarioMarkers':len(re.findall(r'\*\*Escenario \d+:\*\*',stories)),'incompleteGherkin':gherkin,'storyIds':[re.search(r'\*\*((?:US|TS)\d+)\*\*',x)[1] for x in storyrows],'sprints':sprints,'boundedContextHeadings':re.findall(r'^#### BC.+$',text,re.M)}

assert not broken, broken
assert len(storyrows)==43 and not gherkin, 'Incomplete story scenarios'
scenario_counts=[len(re.findall(r'\*\*Escenario \d+:\*\*', row)) for row in storyrows]
assert len(set(scenario_counts))>1 and max(scenario_counts)>=4, 'Story scenarios must reflect different scopes'
assert all(not s['invalidHours'] and not s['invalidStatus'] and set(s['status'])=={'To Do'} for s in sprints.values()), 'Invalid review backlog values'
assert 'IAM' in results['boundedContextHeadings'][-1], 'Generic context must follow operational contexts'
for phrase in ['Nuestro enfoque es','Consideramos que aporta','Esto se confirmará cuando']:
    assert text.count(phrase)==4, 'Missing Sprint Goal template clause: '+phrase
architecture=repo/'assets/architecture/chapter-04'
manifest=json.loads((architecture/'manifest.json').read_text(encoding='utf-8-sig'))
assert len(manifest)==22 and len({d['id'] for d in manifest})==22, 'Expected22distinctarchitectureviews'
for entry in manifest:
    for kind in ('svg','png'):
        asset=(architecture/entry[kind]).resolve()
        assert asset.is_relative_to(repo.resolve()) and asset.is_file(), 'Missing architecture image: '+entry['id']
        assert hashlib.sha256(asset.read_bytes()).hexdigest()==entry['sha256'][kind], 'Architecture image differs from manifest: '+entry['id']
    diagram=ET.parse(architecture/entry['drawio']).getroot()
    assert diagram.tag=='mxfile' and len(diagram.findall('diagram'))==1, 'Invalid native editable: '+entry['id']
    assert (architecture/'fuentes'/f"{entry['id']}.json").is_file(), 'Missing model source: '+entry['id']
    assert asset.is_file(), 'Historical architecture asset missing: '+entry['id']
results['architectureViews']=len(manifest)
for n in (1,2,3,4):
    planning=text.split(f'#### 5.2.{n}.{1}. Sprint Planning {n}',1)[1].split(f'#### 5.2.{n}.2.',1)[0]
    assert all(f'| {field} |' in planning for field in ('Fecha','Hora','Lugar','Preparado por','Participantes previstos')), 'Complete Spanish planning fields required'
    assert not re.search(r'\|\s*(?:—|No registrad[^|]*)\s*\|',planning), 'Incomplete sprint planning field'

# Markdown tables must retain the same number of cells after editorial changes.
table_width=None
for number,row in enumerate(text.splitlines(),1):
    if row.startswith('|') and row.endswith('|'):
        width=len(re.split(r'(?<!\\)\|',row))-2
        if table_width is None: table_width=width
        assert width==table_width, f'Inconsistent table width at line {number}'
    else: table_width=None
assert '## Informe de Trabajo Final\n' in text, 'Unexpected report cover title'
assert 'Our focus is on' not in text, 'Sprint goal must be in Spanish'

av2=repo/'assets/architecture/av2'
c4_manifest=json.loads((av2/'c4-manifest.json').read_text(encoding='utf-8'))
for entry in c4_manifest:
    for extension,digest in entry['sha256'].items():
        asset=av2/(entry['id']+'.'+extension)
        assert hashlib.sha256(asset.read_bytes()).hexdigest()==digest, 'AV2 C4 source differs from manifest: '+entry['id']
    assert ET.parse(av2/(entry['id']+'.drawio')).getroot().tag=='mxfile', 'Invalid AV2 C4 editable'
    assert (av2/(entry['id']+'.svg')).is_file(), 'Historical C4 view missing'
schema=json.loads((av2/'schema.json').read_text(encoding='utf-8'))
tables={t['table']:t for t in schema['tables']}
assert len(tables)==len(schema['tables']), 'Duplicate AV2 table'
for name,table in tables.items():
    fields={f['name']:f for f in table['fields']}
    assert table['primaryKey'] in fields and not fields[table['primaryKey']]['nullable'], 'Invalid AV2 primary key: '+name
    for fk in table['foreignKeys']:
        assert fk['column'] in fields, 'Unknown AV2 FK column: '+name
        assert fk['parentTable'] in tables, 'Unknown AV2 parent: '+fk['parentTable']
        assert fk['parentColumn'] in {f['name'] for f in tables[fk['parentTable']]['fields']}, 'Unknown AV2 referenced column'
    for index in table['indexes']:
        assert set(index['columns'])<=set(fields), 'Unknown AV2 indexed column'
schema_manifest=json.loads((av2/'schema-manifest.json').read_text(encoding='utf-8'))
for entry in schema_manifest:
    asset=av2/entry['svg']
    assert hashlib.sha256(asset.read_bytes()).hexdigest()==entry['sha256'], 'AV2 schema image differs from manifest'
    assert ET.parse(asset).getroot().tag.endswith('svg'), 'Invalid AV2 SVG'
    editable=ET.parse(av2/entry['drawio']).getroot()
    assert editable.tag=='mxfile' and len(editable.findall('diagram'))==1, 'Invalid AV2 editable'
    assert asset.is_file(), 'Historical schema view missing'

current=repo/'assets/architecture/current'
for name in ('c4-context','c4-containers','c4-api-components','database-overview'):
    assert ('assets/architecture/current/'+name+'.svg' in text or 'assets/architecture/current/plantuml/'+name+'.svg' in text), 'Current architecture view missing: '+name
    assert ET.parse(current/(name+'.svg')).getroot().tag.endswith('svg'), 'Invalid current architecture SVG'
    assert ET.parse(current/(name+'.drawio')).getroot().tag=='mxfile', 'Invalid current editable'
current_schema=json.loads((current/'schema.json').read_text(encoding='utf-8'))
assert len(current_schema['tables'])==19 and len(current_schema['foreignKeys'])==33, 'Current schema coverage is incomplete'
assert 'subscription_orders' in current_schema['tables'], 'Payment persistence is missing'

plantuml=current/'plantuml'
diagram_catalog=json.loads((plantuml/'manifest.json').read_text(encoding='utf-8'))
diagram_types=collections.Counter()
for entry in diagram_catalog['diagrams']:
    diagram_types[entry['type']]+=1
    assert 'assets/architecture/current/plantuml/'+entry['svg'] in text, 'Current diagram is not embedded: '+entry['id']
    for extension,digest in entry['sha256'].items():
        asset=plantuml/(entry['id']+'.'+extension)
        assert asset.is_file() and hashlib.sha256(asset.read_bytes()).hexdigest()==digest, 'Diagram differs from its source manifest: '+entry['id']
    source=(plantuml/entry['source']).read_text(encoding='utf-8')
    assert source.startswith('@startuml') and source.rstrip().endswith('@enduml'), 'Invalid PlantUML boundary: '+entry['id']
    assert not re.search(r'!include(?:url)?\s+https?://',source), 'Use local standard-library includes: '+entry['id']
    svg=ET.parse(plantuml/entry['svg']).getroot()
    assert svg.tag.endswith('svg') and not re.search(r'Syntax Error|Unable to parse', ''.join(svg.itertext())), 'Invalid rendered diagram: '+entry['id']
    assert (plantuml/entry['png']).read_bytes().startswith(b'\x89PNG\r\n\x1a\n'), 'Invalid PNG: '+entry['id']
assert set(diagram_types)=={'C4','UML','ERD'}, 'Missing diagram family'
erd_views=[entry for entry in diagram_catalog['diagrams'] if entry['type']=='ERD']
assert set().union(*(set(entry['tables']) for entry in erd_views))==set(current_schema['tables']), 'ERD table coverage differs from PostgreSQL'
assert set().union(*(set(entry['foreignKeys']) for entry in erd_views))=={fk['constraint_name'] for fk in current_schema['foreignKeys']}, 'ERD foreign-key coverage differs from PostgreSQL'
results['currentDiagrams']=dict(diagram_types)

document_links=collections.Counter()
supplemental_docs = {
    'av2': [*(repo/'docs/av2').glob('*.md'), av2/'README.md'],
    'tb2': list((repo/'docs/tb2').glob('*.md')),
}
for milestone, doc in ((milestone, doc) for milestone, docs in supplemental_docs.items() for doc in docs):
    content=doc.read_text(encoding='utf-8-sig')
    for raw in re.findall(r'!?\[[^\]]*\]\(([^\s]+?)(?:\s+"[^"]*")?\)',content):
        link=html.unescape(raw.strip('<>'))
        if re.match(r'^[a-zA-Z]+:',link):continue
        document_links[milestone]+=1
        target,_,anchor=link.partition('#')
        resolved=(doc.parent/unquote(target)).resolve() if target else doc.resolve()
        assert resolved.is_relative_to(repo.resolve()) and resolved.is_file(), f'Missing document link in {doc.name}: {raw}'
        if anchor and resolved.suffix.lower()=='.md':
            headings={slug(h) for h in re.findall(r'^#{1,6} (.+)$',resolved.read_text(encoding='utf-8-sig'),re.M)}
            headings.update(re.findall(r'(?:id|name)=[\"\']([^\"\']+)',resolved.read_text(encoding='utf-8-sig')))
            assert unquote(anchor) in headings, f'Missing document anchor in {doc.name}: {raw}'
proposal=list(csv.DictReader((repo/'docs/av2/sprint3-backlog-proposal.csv').open(encoding='utf-8-sig',newline='')))
assert len({row['Task Id'] for row in proposal})==len(proposal), 'Duplicate Sprint 3 proposal task'
assert all(4<=int(row['Proposed Estimation Hours'])<=8 for row in proposal), 'Invalid proposed task hours'
assert all(row['Proposed Status'] in ('To Do','In Process','To Review','Done') for row in proposal), 'Invalid proposed status'
closure=list(csv.DictReader((repo/'assets/annexes/sprint3-backlog.csv').open(encoding='utf-8-sig',newline='')))
assert closure and len({row['Task Id'] for row in closure})==len(closure), 'Invalid Sprint 3 closure identifiers'
assert all(row['Status']=='To Do' and row['Evidence'].strip() for row in closure), 'Review tasks require To Do and an evidence reference'
assert all(4<=int(row['Estimation (Hours)'])<=8 for row in closure), 'Review tasks must take 4–8 hours'
hypothesis=text.split('#### 1.2.2.3.',1)[1].split('#### 1.2.2.4.',1)[0]
assert hypothesis.count('*Creemos que lograremos*')==7 and '*We believe' not in hypothesis, 'Hypotheses must be in Spanish'
sprint3goal=re.search(r'^\| Objetivo del Sprint 3 \| (.+) \|$',text,re.M)[1]
assert not re.search(r'\b(?:API|REST|PostgreSQL|EF Core|SDK)\b',sprint3goal), 'Sprint 3 goal must describe a business result'
final_backlog=list(csv.DictReader((repo/'assets/annexes/sprint4-backlog.csv').open(encoding='utf-8-sig',newline='')))
assert len({row['Task Id'] for row in final_backlog})==len(final_backlog), 'Duplicate Sprint 4 task'
assert all(4<=int(row['Estimation (Hours)'])<=8 and row['Status']=='To Do' for row in final_backlog), 'Invalid Sprint 4 task'
for row in final_backlog:
    task_id = row['Task Id']
    assert row['Assigned To'].strip(), f'{task_id} is missing an assignee'
    if row['Status'] == 'Done':
        assert row['Evidence'].strip(), f'{task_id} is Done without recorded evidence'
coverage=list(csv.DictReader((repo/'docs/tb2/requirements-coverage.csv').open(encoding='utf8',newline='')))
coverage_ids=[row['Story Id'] for row in coverage]
assert len(set(coverage_ids))==len(coverage_ids), 'A TB2 story appears more than once in the coverage matrix'
assert set(coverage_ids)==set(results['storyIds']), 'TB2 coverage must include every story'
results['tb2']={'tasks':len(final_backlog),'hours':sum(int(row['Estimation (Hours)']) for row in final_backlog),'coverage':len(coverage),'documentLinksChecked':document_links['tb2']}
results['av2']={'tables':len(tables),'foreignKeys':sum(len(t['foreignKeys']) for t in tables.values()),'schemaViews':len(schema_manifest),'documentLinksChecked':document_links['av2'],'proposedTasks':len(proposal),'proposedHours':sum(int(row['Proposed Estimation Hours']) for row in proposal)}
print(json.dumps(results,ensure_ascii=True,indent=2))
