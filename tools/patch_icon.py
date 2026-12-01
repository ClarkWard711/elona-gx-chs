#!/usr/bin/env python3
"""重新编译后修补 exe 图标（HSP 打包器会写坏 48x48 图标）"""
import struct
from PIL import Image
import pefile

OFFICIAL = "/Volumes/Extension/ElonaPlus/ElonaPlusGX/elonapluscgx.exe"   # 图标来源
TARGET   = "/Volumes/Extension/ElonaPlus/GX232/elonapluscgx.exe"          # 要修补的 exe

def icon_blob(path):
    pe = pefile.PE(path, fast_load=True)
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_RESOURCE']])
    for rt in pe.DIRECTORY_ENTRY_RESOURCE.entries:
        if rt.id == 3:
            d = rt.directory.entries[0].directory.entries[0].data.struct
            return pe.get_data(d.OffsetToData, d.Size)
    return None

def main():
    blob = icon_blob(OFFICIAL)
    pe = pefile.PE(TARGET)
    pe.parse_data_directories(directories=[pefile.DIRECTORY_ENTRY['IMAGE_DIRECTORY_ENTRY_RESOURCE']])
    for rt in pe.DIRECTORY_ENTRY_RESOURCE.entries:
        if rt.id == 3:
            data = rt.directory.entries[0].directory.entries[0].data.struct
            if len(blob) > data.Size:
                raise SystemExit(f"空间不足：需要 {len(blob)}，现有 {data.Size}")
            off = pe.get_offset_from_rva(data.OffsetToData)
            pe.__data__[off:off+data.Size] = blob + b"\x00" * (data.Size - len(blob))
            data.Size = len(blob)
        elif rt.id == 14:
            for e in rt.directory.entries:
                gd = e.directory.entries[0].data.struct
                goff = pe.get_offset_from_rva(gd.OffsetToData)
                w,h,cc,resv,planes,bpp,size,nid = struct.unpack_from("<BBBBHHIH", pe.__data__, goff+6)
                struct.pack_into("<BBBBHHIH", pe.__data__, goff+6, 48,48,16,0,1,4,len(blob),nid)
    pe.write(TARGET)
    print("✓ 图标已修补:", TARGET)

if __name__ == "__main__":
    main()
