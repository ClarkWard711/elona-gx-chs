import json, sys
sys.path.insert(0, "/Volumes/Extension/ElonaPlus/zhwork")
from slotfont import encode
P = "/Volumes/Extension/ElonaPlus/build_src/scene1.hsp"
MAP = json.load(open("/Volumes/Extension/ElonaPlus/zhwork/slotmap.json", encoding="utf-8"))
TR = {int(k): v for k, v in json.load(open("/Volumes/Extension/ElonaPlus/zhwork/scene1_tr.json", encoding="utf-8")).items()}
raw = open(P, "rb").read().decode("cp932", "replace")
nl = "\r\n" if "\r\n" in raw else "\n"
lines = raw.split(nl)
buf = bytearray()
for i, l in enumerate(lines):
    if i in TR:
        zh = TR[i].replace("\r", "").replace("\n", " ").replace('"', "＂")
        buf += encode(zh, MAP)
    else:
        try: buf += l.encode("cp932")
        except UnicodeEncodeError: buf += encode(l, MAP)
    if i < len(lines) - 1: buf += nl.encode()
open(P, "wb").write(bytes(buf))
print(f"  ✓ scene1.hsp 写入 {len(TR)} 行中文")
