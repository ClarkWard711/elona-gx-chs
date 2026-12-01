import os, json, sys, glob
sys.path.insert(0, "/Volumes/Extension/ElonaPlus/zhwork")

OLD = json.load(open("/Volumes/Extension/ElonaPlus/zhwork/slotmap.json", encoding="utf-8"))
INV = {}
for ch, hx in OLD.items():
    INV[bytes.fromhex(hx)] = ch

def decode(raw: bytes) -> str:
    out = []
    i = 0
    while i < len(raw):
        two = raw[i:i+2]
        if two in INV:
            out.append(INV[two]); i += 2; continue
        try:
            out.append(two[:2].decode("cp932")); i += 2; continue
        except UnicodeDecodeError:
            pass
        try:
            out.append(raw[i:i+1].decode("cp932")); i += 1
        except UnicodeDecodeError:
            out.append(" "); i += 1
    return "".join(out)

# 1) 把当前数据文件解码回中文
DATA = "/Volumes/Extension/ElonaPlus/GX232/data"
OUT = "/tmp/data_zh"
os.makedirs(OUT, exist_ok=True)
for fn in sorted(os.listdir(DATA)):
    if not fn.endswith((".txt", ".csv")): continue
    raw = open(os.path.join(DATA, fn), "rb").read()
    open(os.path.join(OUT, fn), "w", encoding="utf-8").write(decode(raw))
print("  数据文件解码完成:", len(os.listdir(OUT)))

# 2) 汇总字符集
chars = set()
for f in glob.glob("/Volumes/Extension/ElonaPlus/zhwork/translations*.json") + ["/Volumes/Extension/ElonaPlus/zhwork/final_tr.json"]:
    for v in json.load(open(f, encoding="utf-8")).values(): chars |= set(v)
for v in json.load(open("/Volumes/Extension/ElonaPlus/zhwork/scene1_tr.json", encoding="utf-8")).values(): chars |= set(v)
for f in glob.glob(OUT + "/*.txt") + glob.glob(OUT + "/*.csv"):
    chars |= set(open(f, encoding="utf-8").read())
open("/Volumes/Extension/ElonaPlus/zhwork/charset.txt", "w", encoding="utf-8").write("".join(sorted(chars)))
print("  字符集:", len(chars))

# 3) 从零构建字体（不保留旧映射）
import slotfont
slotfont.OUT_FONT = "/Volumes/Extension/ElonaPlus/zhfont/ElonaCN4.ttf"
m = slotfont.build(sorted(chars), {})
json.dump(m, open("/Volumes/Extension/ElonaPlus/zhwork/slotmap.json", "w", encoding="utf-8"), ensure_ascii=False)
print("  新映射:", len(m))
