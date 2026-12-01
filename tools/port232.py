import os, re, json, sys, shutil
sys.path.insert(0, "/Volumes/Extension/ElonaPlus/zhwork")
from slotfont import encode
from opencc import OpenCC

DATA = "/Volumes/Extension/ElonaPlus/GX232/data"
REF  = "/Volumes/Extension/ElonaPlus/zh-reference/data"
BK   = "/Volumes/Extension/Elona-zh-backup/GX232-orig"
MAP  = json.load(open("/Volumes/Extension/ElonaPlus/zhwork/slotmap.json", encoding="utf-8"))
cc = OpenCC("t2s")
os.makedirs(BK, exist_ok=True)

BLOCK = re.compile(r"^%([^,]+(?:,[^,]+)*),JP\b")

def blocks(p):
    lines = open(p, "rb").read().decode("cp932", "replace").replace("\r\n", "\n").split("\n")
    out = {}; i = 0
    while i < len(lines):
        m = BLOCK.match(lines[i].strip())
        if m:
            key = m.group(1); body = []; j = i + 1
            while j < len(lines) and lines[j].strip() != "%END": body.append(lines[j]); j += 1
            out[key] = body; i = j
        i += 1
    return lines, out

changed = 0
for fn in sorted(os.listdir(DATA)):
    if not fn.endswith((".txt", ".csv")): continue
    p = os.path.join(DATA, fn); bak = os.path.join(BK, fn)
    if not os.path.exists(bak): shutil.copy2(p, bak)
    refp = os.path.join(REF, fn)
    if not os.path.exists(refp):
        continue
    ours, _ = blocks(bak)
    if fn.endswith(".csv"):
        ref = open(refp, "rb").read().decode("cp932", "replace").replace("\r\n", "\n").split("\n")
        if len(ref) == len(ours):
            out = ref
        else:
            out = ours
    else:
        _, rb = blocks(refp)
        out = []; i = 0; n = 0
        while i < len(ours):
            m = BLOCK.match(ours[i].strip())
            if m:
                key = m.group(1); j = i + 1
                while j < len(ours) and ours[j].strip() != "%END": j += 1
                if key in rb and rb[key]:
                    out.append(ours[i]); out.extend(rb[key]); out.append("%END" if j >= len(ours) else ours[j]); n += 1
                    i = j + 1; continue
            out.append(ours[i]); i += 1
        changed += n
    text = "\r\n".join(out)
    text = cc.convert(text)
    if os.environ.get("MODE") == "collect":
        os.makedirs("/tmp/port_out", exist_ok=True)
        open(os.path.join("/tmp/port_out", fn + ".utf8"), "w", encoding="utf-8").write(text)
    else:
        open(p, "wb").write(encode(text, MAP))

print(f"  移植块数 {changed}")
