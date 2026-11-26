#!/usr/bin/env python3
"""
ZIP 伪加密修复脚本（对应课件第 55–56 页）
将所有数据区 frFlags 与目录区 deFlags 的 Bit 0（加密标志位）清零，输出修复后的新文件（不覆盖原文件）。

用法示例：
  python zip_fix_pseudo.py ../labs/04_zip_analysis_and_attacks/01_zip_pseudo_encryption/pseudo_both_flags.zip -o fixed.zip
"""
import argparse
import os
import struct


def fix_pseudo_encryption(src_path: str, dst_path: str) -> None:
    ba = bytearray(open(src_path, "rb").read())
    eocd = ba.rfind(b"PK\x05\x06")
    if eocd == -1:
        raise ValueError("未找到 EOCD (50 4B 05 06)")

    _, _, _, entries_total, _, cd_offset, _ = struct.unpack("<HHHHIIH", ba[eocd + 4 : eocd + 22])
    pos = cd_offset
    patched = 0

    for _ in range(entries_total):
        if ba[pos : pos + 4] != b"PK\x01\x02":
            break
        de_flags = struct.unpack("<H", ba[pos + 8 : pos + 10])[0]
        fn_len, ex_len, cm_len = struct.unpack("<HHH", ba[pos + 28 : pos + 34])
        lfh_off = struct.unpack("<I", ba[pos + 42 : pos + 46])[0]

        if de_flags & 1:
            ba[pos + 8] &= 0xFE
            patched += 1
            print(f"[+] 清除 CD @ 0x{pos + 8:X} deFlags Bit 0 (0x{de_flags:04X} -> 0x{de_flags & ~1:04X})")

        if ba[lfh_off : lfh_off + 4] == b"PK\x03\x04":
            fr_flags = struct.unpack("<H", ba[lfh_off + 6 : lfh_off + 8])[0]
            if fr_flags & 1:
                ba[lfh_off + 6] &= 0xFE
                patched += 1
                print(f"[+] 清除 LFH @ 0x{lfh_off + 6:X} frFlags Bit 0 (0x{fr_flags:04X} -> 0x{fr_flags & ~1:04X})")

        pos += 46 + fn_len + ex_len + cm_len

    open(dst_path, "wb").write(ba)
    print(f"[+] 已写出 {dst_path}（共清零 {patched} 处加密标志位）。若仍无法正常解压，说明为真加密。")


def main() -> None:
    parser = argparse.ArgumentParser(description="清除 ZIP 压缩包全部伪加密标志位")
    parser.add_argument("input", help="输入 ZIP 路径")
    parser.add_argument("-o", "--output", default="", help="输出路径，默认 <原名>_fixed.zip")
    args = parser.parse_args()

    out = args.output
    if not out:
        stem, ext = os.path.splitext(args.input)
        out = f"{stem}_fixed{ext or '.zip'}"
    fix_pseudo_encryption(args.input, out)


if __name__ == "__main__":
    main()
