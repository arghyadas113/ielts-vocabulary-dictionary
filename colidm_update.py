import re,html
import colidm_new as M
DROP={"the tip of the tongue","a drop in the bucket","from scratch","back to the drawing board","fight an uphill battle","with flying colours","know the ropes"}
DROPC={"a narrow escape"}
h=open('index.html').read()
allkeys=set(html.unescape(k).strip().lower().rstrip('. ') for k in re.findall(r'<span class="word" lang="en"[^>]*>([^<]*)</span>',h))
def key(x):
    w=x.lower().split()
    if w and w[0] in ('a','an','the','to') and len(w)>1: w=w[1:]
    return ' '.join(w)
def chseg(ch,nxt): return h.find(f'id="{ch}"'), h.find(f'id="{nxt}"')
# remove idioms
a,b=chseg('idioms','phrasal-verbs'); seg=h[a:b]; rem=0
for w in M.REMOVE_IDM:
    pat=r'<tr[^>]*>\s*<th scope="row" class="col-w"><span class="word"[^>]*>'+re.escape(html.escape(w))+r'</span></th>(?:(?!</tr>).)*</tr>\n?'
    seg,c=re.subn(pat,'',seg,flags=re.S)
    if c!=1: print('MISS',w,c)
    rem+=c; allkeys.discard(w.lower().rstrip('. '))
h=h[:a]+seg+h[b:]
def insert(ch,nxt,pre,text,row):
    global h
    a,b=chseg(ch,nxt); seg=h[a:b]; L=key(text)[0].upper()
    m=re.search(r'<section class="topic" id="'+pre+r'-\d+"[^>]*>\s*<h3[^>]*><span class="t-num" lang="en">'+L+'</span>',seg)
    if not m: print('NO SECTION',L,text); return False
    tb=seg.find('<tbody>',m.start())+7; te=seg.find('</tbody>',tb); pos=te
    for r in re.finditer(r'<tr[^>]*>\s*<th scope="row" class="col-w"><span class="word"[^>]*>([^<]*)</span>',seg[tb:te]):
        if key(html.unescape(r.group(1)))>key(text): pos=tb+r.start(); break
    seg=seg[:pos]+row+seg[pos:]; h=h[:a]+seg+h[b:]; return True
nc=ni=0
for p,pat,bn,ex,tp in M.COL:
    if p in DROPC or p.lower() in allkeys: print('DUP col',p); continue
    row=(f'<tr data-topics="{tp}">\n<th scope="row" class="col-w"><span class="word" lang="en">{html.escape(p)}</span></th>\n'
         f'<td class="pos" lang="en">{html.escape(pat)}</td>\n<td class="bn" lang="bn">{html.escape(bn,quote=False)}</td>\n<td class="ex" lang="en">{html.escape(ex,quote=False)}</td>\n</tr>\n')
    if insert('collocations','idioms','col',p,row): nc+=1; allkeys.add(p.lower())
for p,en,bn,ex in M.IDM:
    if p in DROP or p.lower().rstrip('. ') in allkeys: print('DUP idm',p); continue
    row=(f'<tr data-topics="">\n<th scope="row" class="col-w"><span class="word" lang="en" style="font-size:16.5px">{html.escape(p)}</span></th>\n'
         f'<td class="en" lang="en">{html.escape(en,quote=False)}</td>\n<td class="bn" lang="bn">{html.escape(bn,quote=False)}</td>\n<td class="ex" lang="en">{html.escape(ex,quote=False)}</td>\n</tr>\n')
    if insert('idioms','phrasal-verbs','idm',p,row): ni+=1; allkeys.add(p.lower())
# counts
def fix(ch,nxt,pre):
    global h
    a,b=chseg(ch,nxt); seg=h[a:b]; tot=0
    def sec(m):
        nonlocal tot
        s=m.group(0); n=len(re.findall(r'<th scope="row" class="col-w">',s)); tot+=n
        return re.sub(r'<span class="t-bn">\d+ entries</span>',f'<span class="t-bn">{n} entries</span>',s,count=1)
    seg=re.sub(r'<section class="topic" id="'+pre+r'-\d+".*?</section>',sec,seg,flags=re.S)
    h=h[:a]+seg+h[b:]; return tot
ct=fix('collocations','idioms','col'); it=fix('idioms','phrasal-verbs','idm')
h=h.replace('23 letters · 500 collocations',f'23 letters · {ct} collocations').replace('24 letters · 500 idioms and phrases',f'24 letters · {it} idioms and phrases')
h=h.replace('<span><b>500</b> collocations</span>',f'<span><b>{ct}</b> collocations</span>').replace('<span><b>500</b> idioms &amp; phrases</span>',f'<span><b>{it}</b> idioms &amp; phrases</span>')
h=h.replace('· 500 collocations · 500 idioms &amp; phrases ·',f'· {ct} collocations · {it} idioms &amp; phrases ·')
h=re.sub(r'(Words that go together</span><span class="t-dots" aria-hidden="true"></span><span class="t-count">)\d+',lambda m:m.group(1)+str(ct),h)
h=re.sub(r'(Speaking and writing expressions</span><span class="t-dots" aria-hidden="true"></span><span class="t-count">)\d+',lambda m:m.group(1)+str(it),h)
ot=int(re.search(r'<span><b>(\d+)</b> entries in total</span>',h).group(1)); nt=ot+(ct-500)+(it-500)
h=h.replace(f'<span><b>{ot}</b> entries in total</span>',f'<span><b>{nt}</b> entries in total</span>').replace(f'· {ot} entries in total',f'· {nt} entries in total')
open('index.html','w').write(h)
print('removed idioms',rem,'added col',nc,'idm',ni,'| col',ct,'idm',it,'| total',ot,'->',nt)
