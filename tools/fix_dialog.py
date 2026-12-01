import os, json, sys
from opencc import OpenCC
sys.path.insert(0, "/Volumes/Extension/ElonaPlus/zhwork")

SRC="/Volumes/Extension/ElonaPlus/build_src"
MAP=json.load(open("/Volumes/Extension/ElonaPlus/zhwork/slotmap.json",encoding="utf-8"))
INV={bytes.fromhex(v):k for k,v in MAP.items()}
cc=OpenCC("s2t")   # 简体 → 繁体，尽量落进 JIS 字库

def decode(b):
    out=[];i=0
    while i<len(b):
        two=b[i:i+2]
        if two in INV: out.append(INV[two]); i+=2; continue
        try: out.append(two.decode("cp932")); i+=2; continue
        except UnicodeDecodeError: pass
        try: out.append(b[i:i+1].decode("cp932")); i+=1
        except UnicodeDecodeError: out.append(" "); i+=1
    return "".join(out)

def jis_safe(s):
    t=cc.convert(s)
    res=[]
    for ch in t:
        try:
            ch.encode("cp932"); res.append(ch)
        except UnicodeEncodeError:
            res.append("＊")   # 万不得已
    return "".join(res)

changed=0
for fn in sorted(os.listdir(SRC)):
    if not fn.endswith(".hsp"): continue
    p=os.path.join(SRC,fn)
    raw=open(p,"rb").read()
    nl=b"\r\n" if b"\r\n" in raw else b"\n"
    lines=raw.split(nl)
    hit=0
    for i,l in enumerate(lines):
        if b"dialog" not in l: continue
        txt=decode(l)
        if not any(ord(c)>0x3000 for c in txt): continue
        new=jis_safe(txt)
        try: lines[i]=new.encode("cp932")
        except UnicodeEncodeError: continue
        hit+=1
    if hit:
        open(p,"wb").write(nl.join(lines)); changed+=hit
print("  修正 dialog 行:", changed)
