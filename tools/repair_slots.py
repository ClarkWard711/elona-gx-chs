import json, sys
sys.path.insert(0, "/Volumes/Extension/ElonaPlus/zhwork")
import slotfont

chars = set(open("/Volumes/Extension/ElonaPlus/zhwork/charset.txt", encoding="utf-8").read())
m = json.load(open("/Volumes/Extension/ElonaPlus/zhwork/slotmap.json", encoding="utf-8"))

conflicts = []
for ch, hx in m.items():
    slot_ch = bytes.fromhex(hx).decode("cp932")
    if slot_ch in chars:            # 槽位码位本身就是正文用字 → 冲突
        conflicts.append((ch, hx, slot_ch))
print("  冲突条目:", len(conflicts))
for c in conflicts[:10]: print("   ", c)

if conflicts:
    # 释放这些槽位，重新分配
    used = {bytes.fromhex(v).decode("cp932") for k, v in m.items() if (k, v) not in [(c[0], c[1]) for c in conflicts]}
    free = [(b, c) for b, c in slotfont.slot_list(chars) if c not in used]
    new_map = {k: v for k, v in m.items() if (k, v) not in [(c[0], c[1]) for c in conflicts]}
    for (ch, hx, slot_ch), (b, sc) in zip(conflicts, free):
        new_map[ch] = b.hex()
    json.dump(new_map, open("/Volumes/Extension/ElonaPlus/zhwork/slotmap.json", "w", encoding="utf-8"), ensure_ascii=False)
    slotfont.OUT_FONT = "/Volumes/Extension/ElonaPlus/zhfont/ElonaCN5.ttf"
    slotfont.build(sorted(chars), new_map)
    print("  修复后条目:", len(new_map))
