import os, re, json, hashlib

SRC = "/Volumes/Extension/ElonaPlus/build_src"
OUT = "/Volumes/Extension/ElonaPlus/zhwork/strings.json"

# 匹配 lang("日文", "英文") —— 只取第一个参数里有日文假名/汉字的
LANG = re.compile(r'lang\(\s*"((?:[^"\\]|\\.)*)"\s*,\s*"((?:[^"\\]|\\.)*)"', re.S)
def has_cjk(s):
    return re.search(r'[\u3040-\u30ff\u4e00-\u9fff]', s) is not None

pairs = {}
files = 0
for fn in sorted(os.listdir(SRC)):
    if not fn.endswith(".hsp"): continue
    p = os.path.join(SRC, fn)
    raw = open(p, "rb").read()
    t = raw.decode("cp932", "replace")
    files += 1
    for m in LANG.finditer(t):
        jp, en = m.group(1), m.group(2)
        if not has_cjk(jp): continue
        pairs.setdefault(jp, en)

items = [{"id": hashlib.md5(k.encode("utf-8")).hexdigest()[:12], "jp": k, "en": v} for k, v in pairs.items()]
json.dump(items, open(OUT, "w", encoding="utf-8"), ensure_ascii=False, indent=0)
print(f"  扫描 {files} 个 .hsp")
print(f"  唯一日文字符串 {len(items)} 条")
print(f"  总字符数 {sum(len(i['jp']) for i in items)}")
print(f"  输出 {OUT}")
for it in items[:5]:
    print("   ", it["jp"][:40], "→", it["en"][:30])
