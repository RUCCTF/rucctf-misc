#!/usr/bin/env python3
"""
零依赖 ZIP 结构与标志位检查脚本（对应课件第 50–56 页）
输出每个条目的数据区 frFlags、目录区 deFlags、压缩方式、原始/压缩大小、CRC32 与压缩包注释，
并自动给出伪加密 / CRC32 碰撞 / ZipCrypto Store 明文攻击提示。

用法示例：
  python zip_inspect.py ../labs/04_zip_analysis_and_attacks/01_zip_pseudo_encryption/pseudo_dir_only.zip
"""
import argparse
import struct

COMP_NAMES = {
    0: "Store (0)",
    8: "Deflate (8)",
    99: "WinZip AES (99)",
}


def inspect_zip(path: str) -> None:
    data = open(path, "rb").read()
    print(f"File: {path} ({len(data)} bytes)")
    print(f"Magic: {data[:4].hex(' ').upper()}")

    # Locate EOCD (50 4B 05 06)
    eocd = data.rfind(b"PK\x05\x06")
    if eocd == -1:
        print("[-] 未找到 EOCD (50 4B 05 06)，可能不是标准 ZIP 或文件截断。")
        return

    _, _, entries_disk, entries_total, cd_size, cd_offset, comment_len = struct.unpack(
        "<HHHHIIH", data[eocd + 4 : eocd + 22]
    )
    comment = data[eocd + 22 : eocd + 22 + comment_len]
    trailing = data[eocd + 22 + comment_len :]
    print(f"EOCD @ 0x{eocd:X} | Entries: {entries_total} | CD @ 0x{cd_offset:X} ({cd_size} B)")
    if comment:
        print(f"Comment ({comment_len} B): {comment.decode('utf-8', errors='replace')!r}")
    if trailing:
        print(f"[!] EOCD 之后仍有 {len(trailing)} 字节尾部附加数据！前 32 字节: {trailing[:32]!r}")

    pos = cd_offset
    for idx in range(entries_total):
        if data[pos : pos + 4] != b"PK\x01\x02":
            print(f"[-] 目录项 #{idx} 签名异常 @ 0x{pos:X}")
            break
        (
            ver_made,
            ver_need,
            de_flags,
            de_comp,
            _,
            _,
            crc,
            csize,
            usize,
            fn_len,
            ex_len,
            cm_len,
            _,
            _,
            _,
            lfh_off,
        ) = struct.unpack("<HHHHHHIIIHHHHHII", data[pos + 4 : pos + 46])
        raw_name = data[pos + 46 : pos + 46 + fn_len]
        try:
            name = raw_name.decode("utf-8") if (de_flags & 0x800) else raw_name.decode("gbk")
        except Exception:
            name = raw_name.decode("latin1")

        # Read matching LFH frFlags
        fr_flags = None
        if data[lfh_off : lfh_off + 4] == b"PK\x03\x04":
            fr_flags = struct.unpack("<H", data[lfh_off + 6 : lfh_off + 8])[0]

        fr_enc = bool(fr_flags & 1) if fr_flags is not None else False
        de_enc = bool(de_flags & 1)
        comp_str = COMP_NAMES.get(de_comp, f"Other ({de_comp})")

        print(f"\n[{idx + 1}] {name}")
        print(f"    LFH @ 0x{lfh_off:X} frFlags=0x{fr_flags:04X} (enc={fr_enc}) | CD @ 0x{pos:X} deFlags=0x{de_flags:04X} (enc={de_enc})")
        print(f"    Method={comp_str} | Size={usize} B | Packed={csize} B | CRC32=0x{crc:08X}")

        # Hints
        if fr_enc != de_enc:
            print("    [*] 线索：frFlags 与 deFlags 加密位不一致 -> 极高概率为【ZIP 伪加密】！")
        elif fr_enc and de_enc:
            if de_comp == 99:
                print("    [*] 线索：WinZip AES 加密 -> 明文攻击无效，需走密码线索/爆破。")
            else:
                if 1 <= usize <= 6:
                    print("    [*] 线索：文件 ≤ 6 字节 -> 可尝试【CRC32 碰撞】反推明文！")
                if de_comp == 0 and usize >= 12:
                    print("    [*] 线索：ZipCrypto Store -> 已知 ≥12 B 文件头/尾可用【bkcrack】明文攻击！")
        pos += 46 + fn_len + ex_len + cm_len


def main() -> None:
    parser = argparse.ArgumentParser(description="检查 ZIP 压缩包结构与加密线索")
    parser.add_argument("zipfile", help="目标 ZIP 文件路径")
    args = parser.parse_args()
    inspect_zip(args.zipfile)


if __name__ == "__main__":
    main()
