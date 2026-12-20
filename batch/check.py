"""Usage: python3 /home/claude/work/batch/check.py /home/claude/work/batch/new_X.py
Checks a batch file: format, duplicates against the dictionary and inside the file, letters, bands, topics."""
import re,html,sys,importlib.util
p=sys.argv[1]
spec=importlib.util.spec_from_file_location('m',p); m=importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
N=m.N
h=open('/home/claude/work/index.html').read(); txt=h.lower()
heads=set(html.unescape(k).lower() for k in re.findall(r'<span class="word" lang="en"[^>]*>([^<]*)</span>',h))
form={}
for w,f in re.findall(r'<span class="word" lang="en">([^<]*)</span>.*?Other forms:</span>([^<]*)',h):
    for x in f.split(','): form[x.strip().lower()]=w
topics=set(l.split()[0] for l in open('/home/claude/work/batch/topics.txt'))
seen={};exs=set();bad=0
for e in N:
    try:
        w,b,bp,ipa,tp,syn,ant,forms,S=e
    except Exception as ex: print('FORMAT',e[:1],ex); bad+=1; continue
    if b not in ('6','7','8'): print('BAND',w,b); bad+=1
    for t in tp.split():
        if t.split('.')[0] not in {x.split('.')[0] for x in topics} or ('.' in t and t not in topics): print('TOPIC',w,t); bad+=1
    if not re.search(r'[\u0980-\u09ff]',bp): print('BPRON not Bangla',w); bad+=1
    if not S: print('NO SENSES',w); bad+=1
    for x in [w]+list(forms):
        x=x.lower()
        if x in heads: print('DUP-HEAD',w,'->',x); bad+=1
        elif x in form: print('DUP-FORM',w,'->',x,'(form of',form[x]+')'); bad+=1
        if x in seen and seen[x]!=w: print('DUP-IN-FILE',w,x,seen[x]); bad+=1
        seen[x]=w
    for s in S:
        if len(s)!=4 or s[0] not in ('n','v','adj','adv'): print('SENSE',w,s[:1]); bad+=1; continue
        ex=s[3].lower()
        if ex in txt or ex in exs: print('DUP-EXAMPLE',w); bad+=1
        exs.add(ex)
        if not re.search(r'[\u0980-\u09ff]',s[2]): print('BN missing',w); bad+=1
print(f'{len(N)} entries, {bad} problems')
