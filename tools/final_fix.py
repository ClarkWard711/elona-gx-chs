import os, re, json, sys, time, threading, queue
sys.path.insert(0, "/Volumes/Extension/ElonaPlus/zhwork")
import translate2 as T
from slotfont import encode

SRC = "/Volumes/Extension/ElonaPlus/build_src"
DATA = "/Volumes/Extension/ElonaPlus/GX232/data"
KANA = re.compile(r'[\u3040-\u30ff]')
STR = re.compile(r'"((?:[^"\\]|\\.)*)"')

jobs = []   # (kind, file, line_index, text)

# 1) 源码里仍含假名的字符串字面量
for fn in sorted(os.listdir(SRC)):
    if not fn.endswith(".hsp"): continue
    p = os.path.join(SRC, fn)
    t = open(p, "rb").read().decode("cp932", "replace")
    for m in STR.finditer(t):
        v = m.group(1)
        if KANA.search(v): jobs.append(("src", fn, 0, v))

# 2) manual_JP.txt 的正文行
p = os.path.join(DATA, "manual_JP.txt")
raw = open(p, "rb").read().decode("cp932", "replace")
nl = "\r\n" if "\r\n" in raw else "\n"
mlines = raw.split(nl)
midx = [i for i, l in enumerate(mlines) if KANA.search(l)]
for i in midx: jobs.append(("manual", "manual_JP.txt", i, mlines[i]))

print(f"  源码残留字符串 {sum(1 for j in jobs if j[0]=='src')} 条")
print(f"  manual_JP 行 {len(midx)} 行")

texts = sorted({j[3] for j in jobs})
print(f"  去重后 {len(texts)} 条待译")

results = {}
q = queue.Queue()
for i in range(0, len(texts), 25): q.put(texts[i:i+25])
lock = threading.Lock()

def worker():
    while True:
        try: batch = q.get_nowait()
        except queue.Empty: return
        for attempt in range(3):
            try:
                arr = T.call([{"jp": s} for s in batch])
                if len(arr) != len(batch): raise ValueError
                with lock: results.update(dict(zip(batch, arr)))
                break
            except Exception: time.sleep(2)

ths = [threading.Thread(target=worker) for _ in range(6)]
for t in ths: t.start()
for t in ths: t.join()
print(f"  译出 {len(results)} 条")
json.dump(results, open("/Volumes/Extension/ElonaPlus/zhwork/final_tr.json", "w", encoding="utf-8"), ensure_ascii=False)
