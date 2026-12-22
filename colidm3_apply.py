import re,html
import colidm3 as M, ci_map
SKIP={"against the grain"}
h=open('index.html').read()
allkeys=set(html.unescape(k).strip().lower().rstrip('. ') for k in re.findall(r'<span class="word" lang="en"[^>]*>([^<]*)</span>',h))
def key(x):
    w=x.lower().split()
    if w and w[0] in ('a','an','the','to') and len(w)>1: w=w[1:]
    return ' '.join(w)
def chseg(ch,nxt): return h.find(f'id="{ch}"'), h.find(f'id="{nxt}"')
def insert(ch,nxt,pre,text,row):
    global h
    a,b=chseg(ch,nxt); seg=h[a:b]; L=key(text)[0].upper()
    m=re.search(r'<section class="topic" id="'+pre+r'-\d+"[^>]*>\s*<h3[^>]*><span class="t-num" lang="en">'+L+'</span>',seg)
    if not m: print('NO SECTION',L,text); return False
    tb=seg.find('<tbody>',m.start())+7; te=seg.find('</tbody>',tb); pos=te
    for r in re.finditer(r'<tr[^>]*>\s*<th scope="row" class="col-w"><span class="word"[^>]*>([^<]*)</span>',seg[tb:te]):
        if key(html.unescape(r.group(1)))>key(text): pos=tb+r.start(); break
    h=h[:a]+seg[:pos]+row+seg[pos:]+h[b:]; return True
def badge(b):
    b='8+' if b=='8' else b; return b, f'<span class="band {"b6" if b=="6" else "b7" if b=="7" else "b8"}" title="IELTS Band {b}">{b}</span>'
nc=ni=0
for p,pat,bn,ex,tp,b in M.COL:
    if p.lower().rstrip('. ') in allkeys: print('DUP col',p); continue
    b,bd=badge(b); pos=ci_map.col_pos(pat)
    row=(f'<tr data-topics="{tp}" data-band="{b}" data-pos="{pos}">\n<th scope="row" class="col-w"><span class="word" lang="en">{html.escape(p)}</span>{bd}</th>\n'
         f'<td class="pos" lang="en">{html.escape(pat)}</td>\n<td class="bn" lang="bn">{html.escape(bn,quote=False)}</td>\n<td class="ex" lang="en">{html.escape(ex,quote=False)}</td>\n</tr>\n')
    if insert('collocations','idioms','col',p,row): nc+=1; allkeys.add(p.lower())
for p,en,bn,ex,b,pos,tp in M.IDM:
    if p in SKIP or p.lower().rstrip('. ') in allkeys: print('DUP idm',p); continue
    b,bd=badge(b)
    row=(f'<tr data-topics="{tp}" data-band="{b}" data-pos="{pos}">\n<th scope="row" class="col-w"><span class="word" lang="en" style="font-size:16.5px">{html.escape(p)}</span>{bd}</th>\n'
         f'<td class="en" lang="en">{html.escape(en,quote=False)}</td>\n<td class="bn" lang="bn">{html.escape(bn,quote=False)}</td>\n<td class="ex" lang="en">{html.escape(ex,quote=False)}</td>\n</tr>\n')
    if insert('idioms','phrasal-verbs','idm',p,row): ni+=1; allkeys.add(p.lower())
def fix(ch,nxt,pre):
    global h
    a,b=chseg(ch,nxt); seg=h[a:b]; tot=0
    def sec(m):
        nonlocal tot
        s=m.group(0); n=len(re.findall(r'<th scope="row" class="col-w">',s)); tot+=n
        return re.sub(r'<span class="t-bn">\d+ entries</span>',f'<span class="t-bn">{n} entries</span>',s,count=1)
    seg=re.sub(r'<section class="topic" id="'+pre+r'-\d+".*?</section>',sec,seg,flags=re.S)
    h=h[:a]+seg+h[b:]; return tot
oc=int(re.search(r'(\d+) collocations</p>',h).group(1)); oi=int(re.search(r'(\d+) idioms and phrases</p>',h).group(1))
ct=fix('collocations','idioms','col'); it=fix('idioms','phrasal-verbs','idm')
h=re.sub(r'23 letters · \d+ collocations',f'23 letters · {ct} collocations',h).replace(f'24 letters · {oi} idioms and phrases',f'24 letters · {it} idioms and phrases')
h=h.replace(f'<span><b>{oc}</b> collocations</span>',f'<span><b>{ct}</b> collocations</span>').replace(f'<span><b>{oi}</b> idioms &amp; phrases</span>',f'<span><b>{it}</b> idioms &amp; phrases</span>')
h=h.replace(f'· {oc} collocations · {oi} idioms &amp; phrases ·',f'· {ct} collocations · {it} idioms &amp; phrases ·')
h=re.sub(r'(Words that go together</span><span class="t-dots" aria-hidden="true"></span><span class="t-count">)\d+',lambda m:m.group(1)+str(ct),h)
h=re.sub(r'(Speaking and writing expressions</span><span class="t-dots" aria-hidden="true"></span><span class="t-count">)\d+',lambda m:m.group(1)+str(it),h)
ot=int(re.search(r'<span><b>(\d+)</b> entries in total</span>',h).group(1)); nt=ot+(ct-oc)+(it-oi)
h=h.replace(f'<span><b>{ot}</b> entries in total</span>',f'<span><b>{nt}</b> entries in total</span>').replace(f'· {ot} entries in total',f'· {nt} entries in total')
open('index.html','w').write(h)
print('added col',nc,'idm',ni,'| col',oc,'->',ct,'idm',oi,'->',it,'| total',ot,'->',nt)
