import re,html
R={
't1.1':"final|minor|adjunct",
't1.2':"extent|extreme|heavily|somewhat|associate",
't1.4':"adduce|archetype|autopsy|epitomise|exemplary|exemplify|explore|external|illustrate|induction|inspect|instance|overhaul|physical|precedent|ultimate|cite|survey|analyse|scrutiny|A case in point is ...|For instance, ...|paraphrase: example ↔ instance / case / illustration|Take ... as an example.|For example, in my country ...",
't1.5':"admire|headline|instrument|platform|summit|exponent|actualise|elusive|strategy|performance-enhancing drugs|kill two birds with one stone|aim|fulfil|realise|media literacy",
't1.6':"brief|code|compel|conscription|exceptional|formal|manual",
't2.1':"altitude|elevation",
't2.2':"heart-warming",
't2.3':"drain|efficient|squander|make up for lost time",
't2.4':"alluvial|blossom|branch|desert|fertiliser|the erosion of cultural identity|the apple doesn't fall far from the tree|money doesn't grow on trees|not see the wood for the trees",
't2.5':"bear|conservative|embryo|plague|quarantine|quarry|trap|trough|vegan|xenotransplantation|predatory pricing|an endangered language",
't2.6':"acoustic|conduct|current|impulse|outlet|shock|windfall|renewal|radiation|fuel inflation|fuel misinformation|fuel speculation|get a second wind|wind down|wind up|the nuclear family",
't3.1':"genius|prosthetic|emotional intelligence",
't3.2':"account|net|off the grid",
't3.3':"attachment|performance|turbine|vehicle|appliance",
't3.4':"convey|discourse|liaison|channel",
't3.5':"abort|graphic|instruction|legacy|render",
't3.6':"inventory|fabricate",
't4.1':"manoeuvre",
't4.2':"asylum|bandwidth|complex|detached|fit|kinship|sentimental|agony",
't4.3':"critical|chronic underfunding|a chronic shortage",
't4.4':"doctorate|endure|examine|hospitable|hospitality|nursery|patience|policy|hold your horses",
't4.5':"abuse|fairness|grievance|indignant|induce|persecution|racism|physical|performance-enhancing drugs|doping",
't4.6':"spirit|balance|has both advantages and disadvantages",
't5.1':"abominable|adulterate|barren|regressive|animal welfare",
't5.2':"depression|harbour|slump",
't5.3':"abyss|breach|downside|drawback|loophole|yawning|marginal|marginally|disadvantage|a skills gap|the generation gap|The advantages far outweigh the disadvantages.|has both advantages and disadvantages|Advantages/disadvantages: The main benefit of ... is ...",
't5.4':"fertile|morbidity",
't5.5':"accessory|anaesthetic|guilt|implicate|induce|pharmaceutical|sedative|suspect",
't6.1':"cataclysm|graphic",
't6.2':"commute|ground",
't6.6':"appraise|assess|benchmark|competent|convince|copyright|criteria|divorce|emancipation|evaluate|exhibit|finding|foster|gauge|practise|testament|wisdom|valid|minor|the proof of the pudding is in the eating",
't7.1':"hormone|nourish|spread|a growth mindset",
't7.2':"bid|priceless|quote|reduction|steep",
't7.3':"enquiry|investigate|probe|salvage|be credited with",
't7.4':"materialise|xerox",
't7.5':"abominable|abound|adulterate|aggrandise|a nutrient-rich diet|regressive",
't7.6':"apprenticeship|trade-off|trademark|the illegal wildlife trade",
't8.1':"malpractice",
't8.3':"altruism|pride",
't8.4':"elect|embassy|surgery|the box office|manageable",
't9.2':"against|bandwidth|banking|bankrupt|deposit|initial|mature|statement|withdraw|break the bank|go bananas|climb on the bandwagon|jump on the bandwagon|honesty is the best policy|bank on",
't9.3':"gross|net|taxonomy",
't9.5':"fundamental|subsidence|subsidiary|yield|leverage",
't9.6':"accredit|prior|submit|vigilante",
't10.1':"disillusioned|resourceful",
't10.2':"accommodate|ahead|gap|niche|occupy|universal|it's not rocket science",
't10.3':"abstract|academic|prevention is better than cure",
't10.6':"symbol|witness",
't11.1':"document|aerial",
't11.2':"bold",
't11.4':"xerox|climb the career ladder",
't11.6':"absorb|adjunct|brief|companion|compile|consult|entry|forthcoming|furnish|retain|sensitive|The pie charts give information about ...",
't12.1':"divert|diversify|the majority of / a minority of",
't12.3':"identical|intrinsic|nationalise|nationwide",
't12.5':"absolve|alternative|conviction|credence|declare|dispel|expectation|fallacy|notion|orientation|prior|profession",
't12.6':"mission|register",
't13.1':"exceptional",
't13.2':"kidnap",
't13.4':"extend|immediate|radiation|relatively|extended / expanded|was widened / was extended|a household name",
't13.5':"generate",
't13.6':"affair|causation|ecology|interface|proportion|ratio|symbiosis|a peer-reviewed study",
't14.1':"blossom|carnivore|fruition|heal|herbivore|horticulture|lush|overgrazing|preserve|robust|vegetation|vigorous|bear fruit|eat into",
't14.3':"arsenic|corrosion|element|isotope|metabolism",
't14.4':"remuneration package",
't14.5':"cultivate curiosity|crop up",
't14.6':"a labour shortage",
't15.1':"clientele|collective|concern|conglomerate|enterprise|entrepreneur|interest|liquidate|occupy|overheads|premise|privatisation|reskill|stakeholder|telecommute|terminate|turnover|venture|as busy as a bee|beat around the bush|on the go|hectic|peak",
't15.2':"trafficking",
't15.5':"aerial",
't15.6':"neutral|rocket",
't16.3':"overheads|peer|watchdog|get on like a house on fire|a household name|make yourself at home",
't16.4':"bridge the gap|bridge the gap between|paraphrase: help ↔ assist / aid / facilitate|utilise|facilitate",
't16.5':"adjourn|organisation|spontaneous",
't17.1':"humanities|innocent|spoil|steep",
't17.2':"alternative",
't17.4':"too many cooks spoil the broth",
't17.6':"conservative|preservative|restorative|restorative justice",
't18.1':"adjudicate|undercut|a competitive market|stifle competition|the rat race|offence|entry",
't18.2':"manoeuvre|hit the ground running",
't18.3':"entitle|lead",
't18.4':"concerted|dedicate|interval|a concerted effort|face the music",
't18.6':"comfort|ease|restless|informal|casual|break the ice|make yourself at home",
't19.1':"licence|paint the town red",
't19.2':"authorise|authoritarian|authoritative|authority|mandate|rebel|submit|subversive|the powers that be|paraphrase: allow ↔ permit / enable / authorise",
't19.3':"aim",
't19.6':"bypass|embryo|function|hydraulic|infancy|infant|instance|operate|operation|phase|platform|transnational|At the next stage, ...|Finally, ... / In the final stage, ...",
't20.3':"discriminate|protagonist|reference",
't20.4':"inflammatory|scandal|xenophobia|formidable|intrepid",
't20.5':"dubious|embezzle|erode public trust|a leap of faith|faith",
}
rm={}
for st,ws in R.items():
    for w in ws.split('|'): rm.setdefault(w.strip().lower(),set()).add(st)
h=open('index.html').read(); used=set()
def key(tr):
    th=re.search(r'<th scope="row"[^>]*>(.*?)</th>',tr,re.S)
    if not th: return None
    ws=re.search(r'<span class="word" lang="en"[^>]*>([^<]*)</span>',th.group(1))
    k=ws.group(1) if ws else re.split(r'<span',th.group(1))[0]
    return re.sub(r'<[^>]+>','',html.unescape(k)).strip().lower()
def fix(m):
    tr=m.group(0); k=key(tr)
    if k not in rm: return tr
    cur=re.search(r'data-topics="([^"]*)"',tr).group(1).split()
    new=[t for t in cur if t not in rm[k]]
    if new==cur: return tr
    used.add(k)
    new=[t for t in new if '.' in t or any(x.startswith(t+'.') for x in new)]
    return tr.replace(f'data-topics="{" ".join(cur)}"',f'data-topics="{" ".join(new)}"',1)
h=re.sub(r'<tr data-topics[^>]*>(?:(?!</tr>).)*</tr>',fix,h,flags=re.S)
print('not applied:',sorted(set(rm)-used))
open('index.html','w').write(h)
