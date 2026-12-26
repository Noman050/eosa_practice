import re,json,sys,glob,shutil
from pathlib import Path
import mistune
from bs4 import BeautifulSoup
# Usage: python tools/build-course-data.py /path/to/extracted-archives
# Requires mistune and beautifulsoup4 for this optional build step only.
if len(sys.argv)!=2: raise SystemExit('Usage: python tools/build-course-data.py /path/to/extracted-archives')
ROOT=Path(sys.argv[1]).resolve(); C=ROOT/'course-material-main'; S=ROOT/'scratch-os-main'; F=ROOT/'freertos-labs-main'; O=Path(__file__).resolve().parents[1]
BASE='https://baltig.polito.it/teaching-material/01WMQWQ/'
md=mistune.create_markdown(escape=False,plugins=['table','strikethrough','task_lists'])
def html(t,repo='course-material',path=''):
    from urllib.parse import urljoin
    h=BeautifulSoup(md(t),'html.parser')
    for tag in h.find_all(['script','iframe','object','embed']): tag.decompose()
    for tag in h.find_all(True):
        for a in list(tag.attrs):
            if a.lower().startswith('on'): del tag.attrs[a]
    for a in h.find_all('a',href=True):
        v=a['href'];
        if not v.startswith(('#','https://','http://','mailto:')):
            a['href']=urljoin(BASE+repo+'/-/blob/main/'+path,v)
        if not a['href'].startswith('#'): a['target']='_blank'; a['rel']='noopener noreferrer'
    for im in h.find_all('img',src=True):
        v=im['src'];
        if not v.startswith(('https://','http://','data:')): im['src']=urljoin(BASE+repo+'/-/raw/main/'+path,v)
        im['loading']='lazy'
    return str(h)
def read(p):return p.read_text(encoding='utf-8')
def pathref(p):return str(p.relative_to(C))
titles=['C foundations (optional)','Embedded OS foundations & toolchain','Boot & CPU configuration','Devices, interrupts & system calls','Memory management & protection','Scheduling I','Scheduling II','Synchronization & FreeRTOS','Synchronization & communication','Real-time shared resources','Time & interrupts in an RTOS','File systems & flash','Memory budgets & failure handling','Designing with an RTOS']
weeks=[]; questions=[]
for w in range(1,14):
 p=C/f'self-assessment/week-{w:02}.md'; text=read(p)
 pat=r'^#{2,3} (\d+[a-z]?\. .+?)\n(.*?)(?=^#{1,3} |\Z)'
 for i,m in enumerate(re.finditer(pat,text,re.M|re.S)):
  title,body=m.groups(); parts=re.split(r'<details>\s*<summary>.*?</summary>\s*',body,maxsplit=1,flags=re.S)
  if len(parts)!=2: raise Exception((p,title))
  sol,tail=parts[1].split('</details>',1)
  questions.append(dict(id=f'w{w}-{i+1}',week=w,kind='open',title=title,prompt=html(parts[0].strip(),path=pathref(p)),solution=html(sol.strip()+ '\n'+tail.strip(),path=pathref(p)),source=pathref(p)))
 assert len([q for q in questions if q['week']==w])==text.count('<details>'),(w,len([q for q in questions if q['week']==w]),text.count('<details>'))
 note=C/f'lecture-notes/week-{w:02}.md'; labnum=w+1; labs=[]
 for repo,root in [('scratch-os',S),('freertos-labs',F)]:
  f=root/f'week-{labnum:02}-lab/README.md'
  if f.exists():
   labs.append(dict(title=f'{repo} · laboratory {labnum}',source=f'{repo}/{f.relative_to(root)}',html=html(read(f),repo,str(f.relative_to(root))),url=BASE+repo+'/-/tree/main/'+str(f.parent.relative_to(root))))
 weeks.append(dict(week=w,title=titles[w],notes=html(read(note),path=pathref(note)),source=pathref(note),labs=labs,slides=next((BASE+'course-material/-/blob/main/'+str(f.relative_to(C)) for f in (C/'slides').glob(f'week-{w:02}-*.pdf')),None)))
for category,w in [('file-systems',11),('synchronization',8)]:
 p=C/f'exercises/{category}.md'; t=read(p)
 for m in re.finditer(r'^## (Exercise \d+: .+?)\n(.*?)(?=^#{1,2} |\Z)',t,re.M|re.S):
  title,body=m.groups(); parts=re.split(r'<details>\s*<summary>.*?</summary>\s*',body,maxsplit=1,flags=re.S)
  if len(parts)!=2:raise Exception(title)
  sol,tail=parts[1].split('</details>',1); n=int(re.search(r'\d+',title).group());
  questions.append(dict(id=f'{category}-{n}',week=9 if category=='synchronization' and n>=19 else w,kind='workbook',title=title,prompt=html(parts[0].strip(),path=pathref(p)),solution=html(sol.strip()+'\n'+tail.strip(),path=pathref(p)),source=pathref(p)))
 assert len([q for q in questions if q['id'].startswith(category+'-')])==t.count('<details>')
# Numeric cases computed by the original course tool
sys.path.insert(0,str(C/'tools/schedsim'))
from schedsim.parser import parse_text,set_protocol
from schedsim.engine import simulate
from schedsim.analysis import official_answers
from schedsim.explain import explain_text
from schedsim.generator import generate_text, GENERATED
from schedsim.answers import parse_answers,check_answers
errors=[]
def sched(id,title,t,source,protocol=None,answer=None,difficulty='published'):
 ts=parse_text(t); ts=set_protocol(ts,protocol) if protocol else ts
 # set_protocol mutates in place in some versions
 if ts is None: raise Exception('set_protocol returned None')
 r=simulate(ts); expected=official_answers(r)
 if answer:
  given=parse_answers(answer); keys=list(given); report,score,total,ok=check_answers(r,given,keys=keys)
  if not ok: errors.append((id,report)); return
  expected=[a for a in expected if a.key in keys]
 keys=[dict(key=a.key,value=str(a.value),display=a.text(),numeric=a.numeric) for a in expected]
 algo=r.taskset.algorithm; w=9 if protocol else (5 if algo in ['fcfs','rr','priority','timeline'] else 6)
 questions.append(dict(id=id,week=w,kind='schedule',title=title,prompt=t,source=source,algorithm=algo,protocol=protocol,difficulty=difficulty,keys=keys,trace=[d.reason for d in r.decisions],schedule=r.schedule,solution=explain_text(r,with_answers=True)))
for af in sorted((C/'exercises/scheduling').glob('*-answer.txt')):
 p=af.with_name(af.name.replace('-answer','')); sched('s-'+p.stem,p.stem,read(p),pathref(p),answer=read(af))
for af in sorted((C/'exercises/synchronization').glob('*-answer-*.txt')):
 name,proto=af.stem.split('-answer-'); p=af.with_name(name+'.txt'); sched('s-'+name+'-'+proto,name+' · '+proto.upper(),read(p),pathref(p),protocol=proto,answer=read(af))
for algo in GENERATED:
 for diff in ('easy','medium','hard'):
  for seed in range(1,5):
   t=generate_text(algo,diff,seed); sched(f'g-{algo}-{diff}-{seed}',f'{algo.upper()} · {diff} · {seed}',t,'tools/schedsim/ · generated seed '+str(seed),difficulty=diff)
print('published answer mismatches',errors)
if errors: raise SystemExit('Published answer mismatches: inspect before rebuilding')
# code questions
for lab in (6,7):
 root=S/f'week-{lab:02}-lab/exam-practice'
 for d in sorted(root.glob('q*')):
  if not d.is_dir():continue
  sol=root/'solutions'/d.name; files=[]
  for f in sorted(sol.rglob('*')):
   if f.is_file():
    rel=f.relative_to(sol); starter=d/rel
    files.append(dict(name=str(rel),starter=read(starter) if starter.exists() else '',solution=read(f)))
  assert files
  st=read(d/'STATEMENT.md'); title=st.splitlines()[0].lstrip('# ')
  questions.append(dict(id=f'code-{lab}-{d.name}',week=5 if lab==6 else 6,kind='code',title=title,prompt=html(st,'scratch-os',str((d/'STATEMENT.md').relative_to(S))),files=files,source='scratch-os/'+str((d/'STATEMENT.md').relative_to(S)),localPath=str(d.relative_to(S))))
# C tutorial and lab 9 special supplementary source
p=C/'tutorials/c-programming-basics/README.md'
weeks.insert(0,dict(week=0,title=titles[0],notes=html(read(p),path=pathref(p)),source=pathref(p),labs=[]))
lab=ROOT/'week-09-lab'; extra=dict(title='Separate uploaded Week 9 lab · classic problems',source='week-09-lab/README.md',html=html(read(lab/'README.md'),'freertos-labs','week-09-lab/README.md'),url=BASE+'freertos-labs/-/tree/main/week-09-lab',hints=html(read(lab/'HINTS.md'),'freertos-labs','week-09-lab/HINTS.md'),solutions=html(read(lab/'SOLUTIONS.md'),'freertos-labs','week-09-lab/SOLUTIONS.md'))
weeks[8]['labs'].append(extra)
# source conventions for extra workbook practice
rules=html(read(C/'Exam.md'),path='Exam.md')
# store as JS for file:// operation
obj=dict(weeks=weeks,questions=questions,rules=rules,conventions={k:html(read(C/f'exercises/{k}.md').split('## Exercise 1')[0],path=f'exercises/{k}.md') for k in ['file-systems','synchronization']},mismatches=errors)
(O/'course-data.js').write_text('window.COURSE = '+json.dumps(obj,ensure_ascii=False).replace('</','<\\/')+';\n')
shutil.copy(C/'LICENSE',O/'LICENSE-course-content.txt'); shutil.copy(S/'LICENSE',O/'LICENSE-scratch-os.txt'); shutil.copy(F/'LICENSE',O/'LICENSE-freertos-labs.txt')
print('counts',len(questions),{k:sum(q['kind']==k for q in questions) for k in set(q['kind'] for q in questions)})
