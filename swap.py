import re,html,json
h=open('index.html').read()
MOVE={'t2.2':'t2.1','t2.4':'t2.1','t5.2':'t5.1','t5.4':'t16.6','t7.5':'t5.1','t9.4':'t9.6','t10.5':'t3.6','t12.6':'t12.1'}
KEEP={'t5.4':{'ageing','an ageing population','demographic'},
      't7.5':{'affluent','lavish','disposable income','wealthy'},
      't12.6':{'bilingual','dialect','linguistic','multilingual','vernacular','translation','an endangered language','language acquisition','a language barrier','pick up a language','register'}}
def key(tr):
    th=re.search(r'<th scope="row"[^>]*>(.*?)</th>',tr,re.S)
    ws=re.search(r'<span class="word" lang="en"[^>]*>([^<]*)</span>',th.group(1))
    k=ws.group(1) if ws else re.split(r'<span',th.group(1))[0]
    return re.sub(r'<[^>]+>','',html.unescape(k)).strip().lower()
def dd(l):
    o=[];[o.append(x) for x in l if x not in o];return o
def fix(m):
    tr=m.group(0); cur=re.search(r'data-topics="([^"]*)"',tr).group(1).split()
    if not any(t in MOVE for t in cur): return tr
    k=key(tr); new=[]
    for t in cur:
        if t in MOVE and k not in KEEP.get(t,()):
            d=MOVE[t]; new+= [d.split('.')[0],d]
        else: new.append(t)
    new=dd(new); new=[t for t in new if '.' in t or any(x.startswith(t+'.') for x in new)]
    # reorder pairs
    out=[]
    for t in new:
        if '.' in t: out+=[t.split('.')[0],t]
    out=dd(out)
    return tr.replace(f'data-topics="{" ".join(cur)}"',f'data-topics="{" ".join(out)}"',1)
h=re.sub(r'<tr data-topics[^>]*>(?:(?!</tr>).)*</tr>',fix,h,flags=re.S)
NAMES={'t2.2':'Water &amp; Natural Resources','t2.4':'Weather &amp; Natural Disasters','t5.2':'Gender Equality','t5.4':'Ageing Population','t7.5':'Shopping &amp; Money','t9.4':'Citizens&#x27; Rights &amp; Rules','t10.5':'Animal Testing &amp; Ethics','t12.6':'Language Learning'}
for v,n in NAMES.items():
    h,c=re.subn(r'(<option value="'+re.escape(v)+r'"[^>]*>&nbsp;&nbsp;)[^<(]*( \(\d+\)</option>)',lambda m:m.group(1)+n+m.group(2),h); assert c==1,v
RULES={(2,2):r"\b(water\ scarcity|groundwater|freshwater|drinking\ water|natural\ resource|reservoir|aquifer|mineral|resource|deplet|scarce|water)",
(2,4):r"\b(natural\ disaster|earthquake|hurricane|landslide|cyclone|tsunami|monsoon|weather|tornado|drought|flood|storm|season|humid)",
(5,2):r"\b(gender\ equality|gender\ pay|glass\ ceiling|feminis|patriarch|maternity|paternity|gender|women|sexis)",
(5,4):r"\b(ageing\ population|aging\ population|retirement|pension|elderly|retire|ageing|aging|senior)",
(7,5):r"\b(disposable\ income|bargain|shopping|shopper|retail|purchas|refund|afford|budget|spend|saving|discount)",
(9,4):r"\b(freedom\ of\ speech|human\ right|civil\ right|citizen|liberty|civic|rights|privacy|obey|rule)",
(10,5):r"\b(animal\ testing|animal\ welfare|animal\ right|vivisection|bioethic|ethical|ethics|moral|cruelty)",
(12,6):r"\b(second\ language|mother\ tongue|bilingual|multilingual|language|linguist|dialect|fluen|accent|vocabular|translat)"}
def rr(m):
    a,b=int(m.group(1)),int(m.group(2))
    if (a,b) in RULES: return '['+f'{a}, {b}, '+json.dumps(RULES[(a,b)])+']'
    return m.group(0)
h,c=re.subn(r'\[(\d+), (\d+), "(?:[^"\\]|\\.)*"\]',rr,h); print('rules',c)
open('index.html','w').write(h)
