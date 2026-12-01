import os, re, json, hashlib
SRC="/Volumes/Extension/ElonaPlus/build_src"
OUT="/Volumes/Extension/ElonaPlus/zhwork/strings2.json"
STR=re.compile(r'"((?:[^"\\]|\\.)*)"')
JK=re.compile(r'[\u3040-\u30ff]')
seen={}
for fn in sorted(os.listdir(SRC)):
    if not fn.endswith(".hsp"): continue
    t=open(os.path.join(SRC,fn),"rb").read().decode("cp932","replace")
    for line in t.split("\n"):
        code=line.split(";")[0]
        for m in STR.finditer(code):
            v=m.group(1)
            if JK.search(v): seen.setdefault(v, "")
items=[{"id":hashlib.md5(k.encode()).hexdigest()[:12],"jp":k,"en":""} for k in seen]
json.dump(items, open(OUT,"w",encoding="utf-8"), ensure_ascii=False, indent=0)
print(f"  唯一日文字面量 {len(items)} 条，字符 {sum(len(i['jp']) for i in items)}")
