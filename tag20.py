import re, sys, json, html as H
sys.path.insert(0, '/home/claude/work')
from topics20 import T
PHRASES = ["sea level","ice cap","extreme weather","acid rain","clean energy","machine learning","social media","video call","higher education","online learning","distance learning","virtual class","remote learning","digital learning","drink driving","rush hour","fast food","junk food","food security","food production","public transport","air travel","green space","death penalty","capital punishment","identity theft","online fraud","young offender","law enforce","cost of living","interest rate","work from home","flexible hours","work-life balance","public service","clinical trial","public opinion","older people","young people","video game","social problem","social cohesion","birth rate","sleep rough","low-income","medical service","road safety","time management","healthy lifestyle","physical activit","fossil fuel","mental health","sea levels","climate change","global warming","greenhouse gas","natural resource"]
GENERIC = set("data test value interest power design image post service measure body event building structure method sample develop advance novel natural remote raise stage band player feel bond press mark score grade fine sentence supply relations exchange collection protect device app phone exhaust dump plane market spend money buy local network platform stream speed cycle staff boss sleep weight heart muscle learning education class level weather extreme food public transport work time management life home social media communit online digital energy clean young people older safety road air travel rate birth fast physical medical clinical opinion problem service health climate change global".split())
SUB = []   # (topic_index, sub_index, regex)
for ti, (tn, subs) in enumerate(T, 1):
    for si, (sn, st) in enumerate(subs, 1):
        s = " " + st + " "; toks = []
        for p in PHRASES:
            if " " + p + " " in s or s.find(" " + p) >= 0 and p in st:
                if p in st: toks.append(p); s = s.replace(p, " ")
        toks += [t for t in s.split() if t not in GENERIC and len(t) > 2]
        toks = sorted(set(toks), key=len, reverse=True)
        if toks: SUB.append((ti, si, re.compile(r"\b(" + "|".join(re.escape(t.rstrip("$")) + (r"\b" if t.endswith("$") else "") for t in toks) + r")", re.I)))
def _t(s): return H.unescape(re.sub(r"<[^>]+>", " ", s))
def tags(row):
    head = " ".join(_t(m) for m in re.findall(r'<(?:th|td) [^>]*class="(?:hw|col-w|en)"[^>]*>(.*?)</(?:th|td)>', row, re.S))
    ex = " ".join(_t(m) for m in re.findall(r'<td class="ex"[^>]*>(.*?)</td>', row, re.S))
    sc = {}
    for ti, si, rx in SUB:
        hv = len(rx.findall(head))
        if hv: sc[(ti, si)] = 3 * hv + len(rx.findall(ex))
    # topic totals
    tt = {}
    for (ti, si), v in sc.items(): tt[ti] = tt.get(ti, 0) + v
    tops = [t for t in sorted(tt, key=lambda t: -tt[t]) if tt[t] >= 2][:2]
    out = []
    for ti in tops:
        best = max((k for k in sc if k[0] == ti), key=lambda k: sc[k])
        out += ["t%d" % ti, "t%d.%d" % best]
    return out
if __name__ == "__main__":
    src, dst = sys.argv[1], sys.argv[2]
    h = open(src).read()
    cnt = {}
    def fix(m):
        row = m.group(0); tg = tags(row)
        for t in tg: cnt[t] = cnt.get(t, 0) + 1
        return re.sub(r'data-topics="[^"]*"', 'data-topics="' + " ".join(tg) + '"', row, count=1)
    h = re.sub(r'<tr data-topics="[^"]*".*?</tr>', fix, h, flags=re.S)
    opts = '<option value="">All topics</option>'
    for ti, (tn, subs) in enumerate(T, 1):
        opts += '<optgroup label="%d. %s"><option value="t%d">%s — all (%d)</option>' % (ti, H.escape(tn), ti, H.escape(tn), cnt.get("t%d" % ti, 0))
        for si, (sn, _) in enumerate(subs, 1):
            opts += '<option value="t%d.%d">&nbsp;&nbsp;%s (%d)</option>' % (ti, si, H.escape(sn), cnt.get("t%d.%d" % (ti, si), 0))
        opts += '</optgroup>'
    h, n = re.subn(r'(<select id="topicsel"[^>]*>).*?(</select>)', lambda m: m.group(1) + "\n    " + opts + "\n  " + m.group(2), h, count=1, flags=re.S)
    assert n == 1
    open(dst, "w").write(h)
    tagged = len(re.findall(r'data-topics="t', h)); total = len(re.findall(r'<tr data-topics=', h))
    print("tagged", tagged, "of", total)
    for ti, (tn, subs) in enumerate(T, 1): print(ti, tn, cnt.get("t%d" % ti, 0), [cnt.get("t%d.%d" % (ti, si), 0) for si in range(1, 7)])
