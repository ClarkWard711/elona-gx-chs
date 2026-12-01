import os, json, sys
sys.path.insert(0, "/Volumes/Extension/ElonaPlus/zhwork")
from slotfont import encode

SRC = "/Volumes/Extension/ElonaPlus/build_src"
MAP = json.load(open("slotmap.json", encoding="utf-8"))
def load(pairs_json, trans_json):
    items = {x["id"]: x["jp"] for x in json.load(open(pairs_json, encoding="utf-8"))}
    tr = json.load(open(trans_json, encoding="utf-8"))
    return {items[k]: v for k, v in tr.items() if k in items}

jp2zh = {}
jp2zh.update(load("strings.json", "translations.json"))
jp2zh.update(load("strings2.json", "translations2.json"))
jp2zh.update(load("strings3.json", "translations3.json"))
print(f"  映射条目: {len(jp2zh)}")

pairs = []
for jp, zh in jp2zh.items():
    try: old = jp.encode("cp932")
    except UnicodeEncodeError: continue
    zh = zh.replace("\r", "").replace("\n", "\\n").replace("\t", " ")
    zh = zh.replace('"', "＂")
    pairs.append((b'"' + old + b'"', b'"' + encode(zh, MAP) + b'"'))
pairs.sort(key=lambda x: -len(x[0]))

total = 0
for fn in sorted(os.listdir(SRC)):
    if not fn.endswith(".hsp"): continue
    p = os.path.join(SRC, fn)
    data = open(p, "rb").read()
    n = 0
    for old, new in pairs:
        if old in data:
            n += data.count(old)
            data = data.replace(old, new)
    if n:
        open(p, "wb").write(data); total += n
print(f"  替换字符串 {total} 处")
