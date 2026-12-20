import re,html
from partsnew import REMOVE,ADD
h=open('index.html').read()
TAG={'Word':'tag-word','Collocation':'tag-collocation','Phrase':'tag-phrase','Idiom':'tag-idiom','Synonym set':'tag-synonym','Phrasal verb':'tag-phrasal','Linking word':'tag-linking'}
def body(i):
    a=h.find(f'id="part-{i}"'); b=h.find('<tbody>',a)+7; e=h.find('</tbody>',b); return b,e
existing=set()
for i in range(1,8):
    b,e=body(i)
    for w in re.findall(r'<span class="word"[^>]*>([^<]*)</span>',h[b:e]): existing.add(html.unescape(w).strip().lower())
removed=0
for i,ws in REMOVE.items():
    b,e=body(i); tb=h[b:e]; n0=tb.count('<tr')
    for w in ws:
        pat=r'<tr[^>]*>\s*<th scope="row" class="col-w"><span class="word"[^>]*>'+re.escape(html.escape(w))+r'</span></th>(?:(?!</tr>).)*</tr>\n?'
        tb,c=re.subn(pat,'',tb,flags=re.S)
        if c!=1: print('REMOVE MISS',i,w,c)
        removed+=c; existing.discard(w.lower())
    h=h[:b]+tb+h[e:]
added=0
for p,w,t,bn,ex in ADD:
    if w.lower() in existing: print('DUP',w); continue
    existing.add(w.lower())
    tag=TAG[t.split(' (')[0]]
    row=(f'<tr data-topics="">\n<th scope="row" class="col-w"><span class="word" lang="en" style="font-size:16.5px">{html.escape(w)}</span></th>\n'
         f'<td class="pos" lang="en"><span class="tag {tag}">{html.escape(t)}</span></td>\n<td class="bn" lang="bn">{html.escape(bn,quote=False)}</td>\n'
         f'<td class="ex" lang="en">{html.escape(ex,quote=False)}</td>\n</tr>\n')
    b,e=body(p); h=h[:e]+row+h[e:]; added+=1
tot=0
for i in range(1,8):
    b,e=body(i); n=h[b:e].count('<tr'); tot+=n
    a=h.find(f'id="part-{i}"')
    h=h[:a]+re.sub(r'<span class="t-bn">\d+ entries</span>',f'<span class="t-bn">{n} entries</span>',h[a:a+400],count=1)+h[a+400:]
    print(i,n)
old=int(re.search(r'<span><b>(\d+)</b> IELTS Parts entries</span>',h).group(1))
h=h.replace(f'<span><b>{old}</b> IELTS Parts entries</span>',f'<span><b>{tot}</b> IELTS Parts entries</span>')
h=h.replace(f'· {old} IELTS Parts entries ·',f'· {tot} IELTS Parts entries ·')
h=h.replace(f'<p class="chap-count">7 sections · {old} entries</p>',f'<p class="chap-count">7 sections · {tot} entries</p>')
h=re.sub(r'(Vocabulary for each test section</span><span class="t-dots" aria-hidden="true"></span><span class="t-count">)\d+',lambda m:m.group(1)+str(tot),h)
ot=int(re.search(r'<span><b>(\d+)</b> entries in total</span>',h).group(1)); nt=ot-old+tot
h=h.replace(f'<span><b>{ot}</b> entries in total</span>',f'<span><b>{nt}</b> entries in total</span>').replace(f'· {ot} entries in total',f'· {nt} entries in total')
open('index.html','w').write(h)
print('removed',removed,'added',added,'parts',old,'->',tot,'total',ot,'->',nt)
