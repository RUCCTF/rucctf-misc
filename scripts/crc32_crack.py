#!/usr/bin/env python3
"""
ZIP 小文件 CRC32 碰撞脚本（对应课件第 60 页）
支持 1–4 字节纯 Python 枚举；默认演示《CTF那些事儿》例题 3.zip 中的 pass2.txt (4 B, CRC32=0x96B1EAEF)。

用法示例：
  python crc32_crack.py
  python crc32_crack.py --crc 0x96B1EAEF --len 4
  python crc32_crack.py --crc 0x397E0355 --len 5 --charset lowercase_digits  # 5 字节建议缩窄字符集或用 crc32 逆向工具
"""
import argparse
import itertools
import string
import time
import zlib

CHARSETS = {
    "printable": string.printable[:95],
    "alnum": string.ascii_letters + string.digits,
    "lowercase_digits": string.ascii_lowercase + string.digits,
    "digits": string.digits,
}


def crack_crc32(target_crc: int, length: int, chars: str, stop_first: bool = True) -> list[str]:
    target = target_crc & 0xFFFFFFFF
    hits: list[str] = []
    t0 = time.perf_counter()
    for tup in itertools.product(chars, repeat=length):
        raw = "".join(tup).encode("ascii")
        if (zlib.crc32(raw) & 0xFFFFFFFF) == target:
            hit = raw.decode("ascii")
            elapsed = time.perf_counter() - t0
            print(f"[HIT] {hit!r}  (CRC32=0x{target:08X}, elapsed={elapsed:.2f}s)")
            hits.append(hit)
            if stop_first:
                break
    return hits


def main() -> None:
    parser = argparse.ArgumentParser(description="ZIP 小文件 CRC32 碰撞工具（1–4 字节适用）")
    parser.add_argument("--crc", default="0x96B1EAEF", help="目标 CRC32 十六进制值，默认 0x96B1EAEF (3.zip/pass2.txt)")
    parser.add_argument("--len", type=int, default=4, help="目标文件明文字节长度，默认 4")
    parser.add_argument(
        "--charset",
        default="printable",
        help="预设字符集 (printable/alnum/lowercase_digits/digits) 或直接传自定义字符表",
    )
    parser.add_argument("--all", action="store_true", help="找到首个命中后继续搜索全部碰撞候选")
    args = parser.parse_args()

    target_crc = int(args.crc, 16)
    chars = CHARSETS.get(args.charset, args.charset)
    print(f"Target CRC32: 0x{target_crc:08X} | Length: {args.len} | Charset size: {len(chars)}")
    hits = crack_crc32(target_crc, args.len, chars, stop_first=not args.all)
    if not hits:
        print("[-] 未在当前字符集与长度范围内找到匹配明文。")


if __name__ == "__main__":
    main()
