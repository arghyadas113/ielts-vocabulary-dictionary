import re,html
from newwords4 import N
src=open('addtopic.py').read(); ns={}
exec(src.split('# 1) insert')[0].replace('from newwords import N','N=[]').replace("h=open('index.html').read()","h=''"),ns)
h=open('index.html').read()
heads={html.unescape(k).lower() for k in re.findall(r'<span class="word" lang="en"[^>]*>([^<]*)</span>',h)}
newheads={e[0].lower() for e in N}
# new entries: drop forms that are existing headwords
N2=[]
for e in N:
    e=list(e); e[7]=[f for f in e[7] if f.lower() not in heads and f.lower() not in newheads]; N2.append(tuple(e))
claimed=newheads|{f.lower() for e in N2 for f in e[7]}
allheads=heads|newheads
# clean existing forms lists: remove any form that is a headword (old or new) or claimed by a new entry
changed=0; emptied=0
def fix(m):
    global changed,emptied
    w=html.unescape(m.group(1)).lower(); fs=[x.strip() for x in html.unescape(m.group(2)).split(',') if x.strip()]
    keep=[x for x in fs if x.lower() not in allheads and x.lower() not in claimed and x.lower()!=w]
    if keep==fs: return m.group(0)
    changed+=1
    if not keep: emptied+=1; return m.group(0).split('<span class="fam"')[0]
    return m.group(0).replace(m.group(2),html.escape(', '.join(keep)),1)
h=re.sub(r'<span class="word" lang="en">([^<]*)</span><span class="band [^"]*" title="[^"]*">[^<]*</span><span class="fam" lang="en"><span class="fam-l">Other forms:</span> ([^<]*)</span>',fix,h)
for e in sorted(N2,key=lambda e:e[0]):
    w=e[0].lower(); i=h.find(f'id="letter-{w[0]}"'); tb=h.find('<tbody>',i)+7; te=h.find('</tbody>',tb); pos=te
    for m in re.finditer(r'<tr[^>]*>\s*<th scope="row" class="hw"><span class="word" lang="en">([^<]*)</span>',h[tb:te]):
        if html.unescape(m.group(1)).lower()>w: pos=tb+m.start(); break
    h=h[:pos]+ns['row'](e)+'\n'+h[pos:]
open('index.html','w').write(h)
print('entries with forms cleaned',changed,'fam emptied',emptied,'added',len(N2))
