import re,html,glob,importlib.util,sys
sys.path.insert(0,'/home/claude/work')
src=open('/home/claude/work/addtopic.py').read()
ns={}
exec(src.split('# 1) insert')[0].replace('from newwords import N','N=[]').replace("h=open('index.html').read()","h=''"),ns)
row=ns['row']
h=open('/home/claude/work/index.html').read(); txt=h.lower()
heads=set(html.unescape(k).lower() for k in re.findall(r'<span class="word" lang="en"[^>]*>([^<]*)</span>',h))
form=set()
for w,f in re.findall(r'<span class="word" lang="en">([^<]*)</span>.*?Other forms:</span>([^<]*)',h):
    for x in f.split(','): form.add(x.strip().lower())
taken=heads|form; exs=set(); ALL=[]; skipped=[]
for p in sorted(glob.glob('/home/claude/work/batch/new_*.py')):
    spec=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
    for e in m.N:
        w=e[0].lower(); fs=[x.lower() for x in e[7]]
        if w in taken or any(s[3].lower() in txt or s[3].lower() in exs for s in e[8]): skipped.append((p.split('/')[-1],w)); continue
        e=list(e); e[7]=[x for x in e[7] if x.lower() not in taken]   # drop colliding forms
        taken.add(w); taken.update(x.lower() for x in e[7]); exs.update(s[3].lower() for s in e[8])
        ALL.append(tuple(e))
print('entries',len(ALL),'skipped',len(skipped),skipped[:30])
for e in sorted(ALL,key=lambda e:e[0].lower()):
    w=e[0].lower(); L=w[0]
    i=h.find(f'id="letter-{L}"'); tb=h.find('<tbody>',i)+7; te=h.find('</tbody>',tb)
    pos=te
    for m2 in re.finditer(r'<tr[^>]*>\s*<th scope="row" class="hw"><span class="word" lang="en">([^<]*)</span>',h[tb:te]):
        if html.unescape(m2.group(1)).lower()>w: pos=tb+m2.start(); break
    h=h[:pos]+row(e).replace('data-topics=""','data-topics=""')+'\n'+h[pos:]
open('/home/claude/work/index.html','w').write(h)
