# usage: python3 bake.py <html> <confirmed.json> <version.json out>
# Puts the confirmed "added" entries into the page as window.BAKED_ADDED and refreshes the build id.
import json, re, sys, hashlib, datetime
html, src, vout = sys.argv[1], sys.argv[2], sys.argv[3]
h = open(html).read()
docs = json.load(open(src))
keep = ["word","kind","band","bpron","ipa","pos","en","bn","example","synonyms","antonyms","forms","senses"]
baked = sorted([dict({k: d.get(k) for k in keep if k in d}, id=d.get("id"), confirmed=True) for d in docs if d.get("confirmed")], key=lambda d: d["word"])
js = json.dumps(baked, ensure_ascii=False).replace("</", "<\\/")
h, n = re.subn(r'window\.BAKED_ADDED = \[.*?\];</script>', lambda m: 'window.BAKED_ADDED = ' + js + ';</script>', h, count=1, flags=re.S)
assert n == 1, "placeholder not found"
old = re.search(r'var BUILD = "([0-9a-f]+)"', h).group(1)
new = hashlib.sha1(h.replace(old, '').encode()).hexdigest()[:12]
h = h.replace('var BUILD = "' + old + '"', 'var BUILD = "' + new + '"')
open(html, 'w').write(h)
json.dump({"build": new, "date": datetime.date.today().isoformat()}, open(vout, 'w'))
print("baked", len(baked), "entries:", [d["word"] for d in baked], "build", new)
