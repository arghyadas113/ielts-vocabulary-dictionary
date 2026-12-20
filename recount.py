import re,html
h=open('index.html').read()
total_words=0
for L in 'abcdefghijklmnopqrstuvwxyz':
    i=h.find(f'id="letter-{L}"')
    if i<0: continue
    s=h.rfind('<section',0,i); e=h.find('</section>',i)
    sec=h[s:e]
    ws=[html.unescape(x) for x in re.findall(r'<th scope="row" class="hw"><span class="word" lang="en">([^<]*)</span>',sec)]
    n=len(ws); total_words+=n
    sec2=re.sub(r'<p class="chap-count">\d+ words</p>',f'<p class="chap-count">{n} words</p>',sec)
    sec2=re.sub(r'<p class="chap-range" lang="en"><span>[^<]*</span> — <span>[^<]*</span></p>',f'<p class="chap-range" lang="en"><span>{html.escape(ws[0])}</span> — <span>{html.escape(ws[-1])}</span></p>',sec2)
    h=h[:s]+sec2+h[e:]
    h=re.sub(r'(<a href="#letter-'+L+r'">(?:(?!</a>).)*?<span class="t-range" lang="en">)[^<]*(</span><span class="t-dots" aria-hidden="true"></span><span class="t-count">)\d+',
             lambda m:m.group(1)+html.escape(ws[0])+' – '+html.escape(ws[-1])+m.group(2)+str(n),h,flags=re.S)
alltr=len(re.findall(r'<tr data-topics',h))
old_w=int(re.search(r'<span><b>(\d+)</b> words</span>',h).group(1)); old_t=int(re.search(r'<span><b>(\d+)</b> entries in total</span>',h).group(1))
tot=old_t+(total_words-old_w)
h=h.replace(f'<span><b>{old_w}</b> words</span>',f'<span><b>{total_words}</b> words</span>').replace(f'The End · {old_w} words',f'The End · {total_words} words')
h=h.replace(f'<span><b>{old_t}</b> entries in total</span>',f'<span><b>{tot}</b> entries in total</span>').replace(f'· {old_t} entries in total',f'· {tot} entries in total')
parts=int(re.search(r'<span><b>(\d+)</b> IELTS Parts entries</span>',h).group(1))
h=re.sub(r'<span id="ptext">[^<]*</span>',f'<span id="ptext">0 / {tot-parts:,} learned</span>',h)
h=re.sub(r'<span id="ptext2">[^<]*</span>',f'<span id="ptext2">IELTS Parts: 0 / {parts:,}</span>',h)
# topic dropdown counts
tags=[' '+t+' ' for t in re.findall(r'<tr data-topics="([^"]*)"',h)]
def opt(m):
    v=m.group(1); c=sum(1 for t in tags if ' '+v+' ' in t)
    label=re.sub(r'\(\d+\)$',f'({c})',m.group(3))
    dis=' disabled' if c==0 and '.' in v else ''
    return f'<option value="{v}"{dis}>{label}</option>'
h=re.sub(r'<option value="(t[\d.]+)"( disabled)?>([^<]*)</option>',opt,h)
open('index.html','w').write(h)
print('words',old_w,'->',total_words,'entries',old_t,'->',tot,'rows',alltr)
