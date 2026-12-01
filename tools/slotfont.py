# 构建"槽位字体"：把简体字字形塞进 JIS 二级汉字码位，供 CP932 文本渲染
import json, os, sys
from fontTools.ttLib import TTCollection

SRC_FONT = "/System/Library/Fonts/Hiragino Sans GB.ttc"
OUT_FONT = "/Volumes/Extension/ElonaPlus/zhfont/ElonaCN.ttf"
OUT_MAP  = "/Volumes/Extension/ElonaPlus/zhwork/slotmap.json"

def slot_list(used=()):
    out = []
    for hi in range(0x98, 0xF0):
        for lo in range(0x40, 0xFD):
            b = bytes([hi, lo])
            try: ch = b.decode("cp932")
            except UnicodeDecodeError: continue
            if len(ch) == 1 and 0x4E00 <= ord(ch) <= 0x9FFF and ch not in used:
                out.append((b, ch))
    return out

def encodable(ch):
    try:
        ch.encode("cp932"); return True
    except UnicodeEncodeError:
        return False

def build(chars, existing=None):
    font = TTCollection(SRC_FONT).fonts[0]
    cmap = font.getBestCmap()
    slots = slot_list(set(chars))
    existing = dict(existing or {})
    need = [c for c in chars if not encodable(c) and c not in existing]
    print(f"  需要槽位的字符: {len(need)}（可用槽位 {len(slots)}）")
    if len(need) > len(slots):
        print("  ✗ 槽位不足"); return None
    mapping = dict(existing)
    used_slots = {bytes.fromhex(v).decode("cp932") for v in existing.values()}
    slots = [(b, c) for b, c in slots if c not in used_slots]
    for ch, (b, slot_ch) in zip(need, slots):
        gn = cmap.get(ord(ch))
        if gn is None:
            print(f"  ⚠ 字体缺字形: {ch} ({hex(ord(ch))})"); continue
        mapping[ch] = b.hex()
    # 把「全部」映射写进字体（含已有映射）
    for ch, hexb in mapping.items():
        gn = cmap.get(ord(ch))
        if gn is None: continue
        slot_ch = bytes.fromhex(hexb).decode("cp932")
        for table in font["cmap"].tables:
            if table.isUnicode():
                table.cmap[ord(slot_ch)] = gn
    for rec in font["name"].names:
        if rec.nameID in (1, 4, 6, 16):
            rec.string = "ElonaCN"
    os.makedirs(os.path.dirname(OUT_FONT), exist_ok=True)
    font.save(OUT_FONT)
    json.dump(mapping, open(OUT_MAP, "w", encoding="utf-8"), ensure_ascii=False)
    print(f"  ✓ {OUT_FONT}（{len(mapping)} 个槽位映射）")
    return mapping

def encode(text, mapping):
    """把文本编码成 CP932 字节；不在 JIS 的字用槽位字节"""
    out = bytearray()
    for ch in text:
        if ch in mapping:
            out += bytes.fromhex(mapping[ch])
        else:
            out += ch.encode("cp932")
    return bytes(out)

if __name__ == "__main__":
    chars = set()
    for f in sys.argv[1:]:
        chars |= set(open(f, encoding="utf-8").read())
    build(sorted(chars))
