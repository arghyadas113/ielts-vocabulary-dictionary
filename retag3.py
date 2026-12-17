import re,html
h=open('index.html').read()
def dedupe(t):
    seen=[];[seen.append(x) for x in t.split() if x not in seen]; return ' '.join(seen)

TAG0={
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
TAG={
't2.2':['drought','shortage','scarce','deplete','exploit','irrigate','reservoir','aquifer','finite','resource','mineral','conserve','squander','sustainable','groundwater','desalination','renewable','deplete natural reserves','finite resources','scarce resources','an acute shortage','a sustainable future','sustainable consumption'],
't2.4':['drought','inundate','monsoon','heatwave','catastrophe','disaster','earthquake','tsunami','humid','relief','evacuate','devastating','floodplain','cataclysm','extreme weather events','an ecological catastrophe','climate-induced migration'],
't5.2':['feminism','gender','discriminate','prejudice','stereotype','patriarchal','empower','egalitarian','parity','maternal','gender stereotypes','perpetuate stereotypes','discriminate against','gender equality'],
't5.4':['elderly','pension','retirement','longevity','dementia','life expectancy','the older generation','generation'],
't7.5':['bargain','retail','purchase','consumerism','consumption','affordable','frugal','extravagant','impulse','wholesale','brand','materialistic','savings','impulse buying','brand loyalty','a consumer society','materialistic values','a 10% discount / a reduced rate','paraphrase: buy ↔ purchase / acquire','paraphrase: cheap ↔ inexpensive / affordable / low-cost','price out'],
't9.4':['citizenship','civic','civil','liberty','freedom','privacy','law-abiding','censorship','surveillance','abide','comply','a breach of privacy','civic engagement','curtail civil liberties','invade privacy','a law-abiding citizen','press freedom','mass surveillance'],
't10.5':['ethics','moral','humane','xenotransplantation','cloning','controversial','dilemma','animal welfare','ethical implications','genetic engineering','a controversial issue'],
't12.6':['fluent','proficient','interpret','acquire','immerse','a broad vocabulary','language acquisition'],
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
