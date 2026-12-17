import re,html,sys
from newwords import N
h=open('index.html').read()
E=html.escape
POS={'n':('noun','n.'),'v':('verb','v.'),'adj':('adjective','adj.'),'adv':('adverb','adv.')}
def ab(p): t,a=POS[p]; return f'<abbr title="{t}">{a}</abbr>'
def multi(vals,poss=None):
    if len(vals)==1: return E(vals[0],quote=False)
    out='<span class="sn">1.</span> '+E(vals[0],quote=False)
    for i,v in enumerate(vals[1:]):
        p=f' <i class="spos">{POS[poss[i+1]][1]}</i>' if poss else ''
        out+=f'<span class="sense"><span class="sn">{i+2}.</span>{p} {E(v,quote=False)}</span>'
    return out
def dedupe(t):
    seen=[];[seen.append(x) for x in t.split() if x not in seen]; return ' '.join(seen)
def row(e):
    w,b,bp,ipa,tp,syn,ant,forms,S=e
    band='8+' if b=='8' else b; cls={'6':'b6','7':'b7','8+':'b8'}[band]
    pl=[];[pl.append(s[0]) for s in S if s[0] not in pl]
    fam=f'<span class="fam" lang="en"><span class="fam-l">Other forms:</span> {E(", ".join(forms))}</span>' if forms else ''
    poss=[s[0] for s in S]
    return (f'<tr data-topics="{dedupe(tp)}" data-band="{band}">\n'
     f'<th scope="row" class="hw"><span class="word" lang="en">{E(w)}</span><span class="band {cls}" title="IELTS Band {band}">{band}</span>{fam}</th>\n'
     f'<td class="pron"><span class="bpron" lang="bn">{bp}</span><span class="ipa" lang="en">{E(ipa)}</span></td>\n'
     f'<td class="pos" lang="en">{" / ".join(ab(p) for p in pl)}</td>\n'
     f'<td class="en" lang="en">{multi([s[1] for s in S],poss)}</td>\n'
     f'<td class="bn" lang="bn">{multi([s[2] for s in S])}</td>\n'
     f'<td class="ex" lang="en">{multi([s[3] for s in S])}</td>\n'
     f'<td class="syn" lang="en">{E(syn)}</td>\n<td class="ant" lang="en">{E(ant)}</td>\n</tr>')
# 1) insert new rows into letter sections
for e in sorted(N,key=lambda e:e[0]):
    w=e[0]; L=w[0]
    i=h.find(f'id="letter-{L}"'); tb=h.find('<tbody>',i)+7; te=h.find('</tbody>',tb)
    body=h[tb:te]; pos=None
    for m in re.finditer(r'<tr[^>]*>\s*<th scope="row" class="hw"><span class="word" lang="en">([^<]*)</span>',body):
        if html.unescape(m.group(1)).lower()>w: pos=tb+m.start(); break
    if pos is None: pos=te
    h=h[:pos]+row(e)+'\n'+h[pos:]
# 2) retag existing rows
TAG={
't1.3':['platform','virtual','interact'],
't2.1':['emission','drought','glacier','renewable','deforestation','mitigate','adapt','emit greenhouse gases','carbon emissions','carbon sequestration','a carbon tax','an over-reliance on fossil fuels','phase out fossil fuels'],
't3.1':['algorithm','automation','artificial','sentient','autonomy'],
't3.4':['bandwidth','connectivity','broadband','notify'],
't4.1':['nutrition','sedentary','cardiovascular','stamina','chronic','metabolism','fit','obese','immunisation'],
't5.2':['destitute','shelter','homeless','impoverished','charity','evict','displace'],
't6.4':['delinquency','juvenile','vandalism','truancy','offend','rehabilitate','deter'],
't6.5':['hacker','malware','fraud','breach','encryption','scam','cyberbullying'],
't8.2':['layoff','recession','welfare','workforce','livelihood','redundant','unemployment'],
't8.5':['telecommute','freelance','flexible','commute','hybrid','productivity','isolated','the gig economy'],
't8.6':['burnout','workload','overtime','leisure','flexitime','stressful'],
't9.1':['infrastructure','welfare','sanitation','utility','subsidy','amenity','healthcare','municipal','taxpayer'],
't10.4':['hypothesis','empirical','replicate','specimen','observation','methodology','vary','laboratory'],
't11.1':['broadcast','channel','documentary','commercial','streaming'],
't11.2':['headline','journalism','tabloid','broadsheet','coverage','circulate','press freedom'],
't11.5':['viral','addict','social media influencers'],
't12.1':['multicultural','ethnic','heritage','diverse','tolerate','assimilate','integrate','custom'],
't12.2':['tariff','commodity','multinational','globalisation','embargo','outsource'],
't12.4':['diplomacy','treaty','sanction','sovereignty','bilateral','summit','ally','negotiate'],
't13.2':['upbringing','nurture','toddler','sibling','formative','adolescent','innocent'],
't13.3':['divorce','engage'],
't13.5':['elderly','youth','outdated','conservative','traditional','generation'],
't14.4':['agriculture','harvest','pesticide','fertiliser','livestock','organic','yield','irrigate','crop yields'],
't14.6':['famine','malnutrition','starvation','shortage','staple','scarce'],
't15.2':['gridlock','bottleneck','congestion','commute'],
't15.3':['pedestrian','reckless'],
't15.4':['sightseeing','itinerary','ecotourism','hospitality','landmark','attraction','souvenir','a tourist trap'],
't15.5':['turbulent','the departure lounge'],
't15.6':['fare','transit','commute'],
't16.5':['zoning','sprawl','suburb','high-rise'],
't16.6':['overpopulation','overcrowded','dense'],
't17.3':['exhibit','artefact','curator','archive','gallery'],
't17.4':['monument','edifice','restore','landmark'],
't17.5':['archaeology','relic','antique'],
't17.6':['conserve','restore','safeguard','preserve'],
't18.2':['aerobic','stamina','take regular exercise'],
't18.5':['immerse'],
't19.1':['landscape','abstract'],
't19.4':['facade','aesthetic','blueprint','architecture'],
't19.5':['copyright','creativity','entertain','innovate','fast fashion'],
't20.1':['punctual','habitual','routine','my daily routine','schedule'],
't20.2':['pastime','leisure','recreation','enthusiasm','a hobby I picked up recently'],
't20.6':['procrastinate','efficient','priority'],
}
want={}
for st,ws in TAG.items():
    for w in ws: want.setdefault(w.lower(),[]).append(st)
hit=set()
def fix(m):
    tr=m.group(0)
    th=re.search(r'<th scope="row"[^>]*>(.*?)</th>',tr,re.S)
    if not th: return tr
    ws=re.search(r"<span class=\"word\" lang=\"en\"[^>]*>([^<]*)</span>",th.group(1))
    key=html.unescape(ws.group(1) if ws else re.split(r'<span',th.group(1))[0]).strip().lower()
    key=re.sub(r'<[^>]+>','',key).strip()
    if key not in want: return tr
    hit.add(key)
    add=[]
    for st in want[key]: add+=[st.split('.')[0],st]
    a=re.match(r'<tr([^>]*)>',tr).group(1)
    cur=re.search(r'data-topics="([^"]*)"',a)
    if cur: na=a.replace(cur.group(0),f'data-topics="{dedupe(cur.group(1)+" "+" ".join(add)).strip()}"')
    else: na=f' data-topics="{dedupe(" ".join(add))}"'+a
    return f'<tr{na}>'+tr[len(re.match(r"<tr[^>]*>",tr).group(0)):]
h=re.sub(r'<tr[^>]*>(?:(?!</tr>).)*</tr>',fix,h,flags=re.S)
print('missed:',sorted(set(want)-hit))
open('index.html','w').write(h)
