#!/usr/bin/env python3
"""
零依赖 RAR 4 顺序块结构与异常检测脚本（对应课件第 64–70 页）
逐块解析 RAR 4 的 MARK(0x72) / MAIN(0x73) / FILE(0x74) / SUBBLOCK(0x7A) / ENDARC(0x7B)，
自动提示 RAR 4 vs RAR 5 版本、0x7A 隐藏文件头异常以及 0x80 / 0x04 伪加密标志位。

用法示例：
  python rar4_inspect.py ../labs/05_rar_analysis_and_attacks/02_rar4_header_repair/rar4_hidden_file.rar
"""
import argparse
import struct

BLOCK_NAMES = {
    0x72: "MARK_HEAD (标记块)",
    0x73: "MAIN_HEAD (归档头)",
    0x74: "FILE_HEAD (文件头)",
    0x75: "COMM_HEAD (旧注释块)",
    0x7A: "NEWSUB_HEAD (子块 — 常见篡改隐藏文件头位置！)",
    0x7B: "ENDARC_HEAD (结尾块 Terminator)",
}


def inspect_rar(path: str) -> None:
    data = open(path, "rb").read()
    print(f"File: {path} ({len(data)} bytes)")
    if data.startswith(b"Rar!\x1a\x07\x01\x00"):
        print("[i] 魔数 52 61 72 21 1A 07 01 00 -> 这是 RAR 5 格式（ARCHPR 不支持，爆破需用 rar2john + John/Hashcat -m 13000）。")
        return
    if not data.startswith(b"Rar!\x1a\x07\x00"):
        print(f"[-] 魔数不是标准 RAR 4/5：{data[:8].hex(' ').upper()}")
        return

    print("[+] 魔数 52 61 72 21 1A 07 00 -> RAR 4 格式\n")
    pos = 0
    idx = 0
    while pos + 7 <= len(data):
        head_crc, head_type, head_flags, head_size = struct.unpack("<HBHH", data[pos : pos + 7])
        idx += 1
        type_name = BLOCK_NAMES.get(head_type, f"UNKNOWN (0x{head_type:02X})")
        add_size = 0
        if (head_flags & 0x8000) or head_type in (0x74, 0x7A):
            if pos + 11 <= len(data):
                add_size = struct.unpack("<I", data[pos + 7 : pos + 11])[0]

        print(
            f"[Block #{idx}] @ 0x{pos:04X} | TYPE=0x{head_type:02X} (@0x{pos+2:04X}) {type_name}"
        )
        print(
            f"           CRC=0x{head_crc:04X} | FLAGS=0x{head_flags:04X} (@0x{pos+3:04X}) | HEAD_SIZE={head_size} | ADD_SIZE={add_size}"
        )

        if head_type == 0x73 and (head_flags & 0x0080):
            print(f"           [!] 归档头 Bit 7 (0x80) 已置位 (@0x{pos+3:04X}) -> 疑似加密头或【RAR4 归档头伪加密】！")

        if head_type in (0x74, 0x7A) and head_size >= 32 and pos + head_size <= len(data):
            pack_size, unp_size, _, _, _, _, _, name_size = struct.unpack("<IIBI IBBH".replace(" ", ""), data[pos + 7 : pos + 28])
            name_bytes = data[pos + 32 : pos + 32 + name_size]
            name = name_bytes.decode("utf-8", errors="replace")
            print(f"           Filename={name!r} | Pack={pack_size} B | Unpack={unp_size} B")
            if head_type == 0x7A:
                print(f"           [!] 警告：该块含文件名 {name!r} 但类型为 0x7A -> 极可能被篡改！将偏移 0x{pos+2:04X} 从 7A 改回 74 可找回隐藏文件。")
            if head_flags & 0x0004:
                print(f"           [!] 警告：文件头 Bit 2 (0x04) 已置位 (@0x{pos+3:04X}) -> 疑似加密或【RAR4 文件头伪加密】！")

        if head_type == 0x7B:
            trailing = data[pos + head_size :]
            if trailing:
                print(f"           [!] 结尾块 0x7B 之后仍有 {len(trailing)} 字节尾部附加数据：{trailing[:32]!r}")
            break

        step = head_size + add_size
        if step <= 0:
            print("[-] 块步长异常，终止解析。")
            break
        pos += step


def main() -> None:
    parser = argparse.ArgumentParser(description="解析 RAR 4 块结构并检测隐藏文件头与伪加密标志位")
    parser.add_argument("rarfile", help="目标 RAR 文件路径")
    args = parser.parse_args()
    inspect_rar(args.rarfile)


if __name__ == "__main__":
    main()
