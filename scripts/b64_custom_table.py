#!/usr/bin/env python3
"""
Base64 自定义换表编解码脚本（对应课件第 31–32 页）
支持指定 64 字符自定义码表直接解码，或当码表含未知占位符 '*'（≤5 位）时自动排列补全。

用法示例：
  python b64_custom_table.py --mode decode --table "<64字符表>" --text "<密文>"
  python b64_custom_table.py --mode solve-missing --table "JASGBWcQPRXEFLbCDIlmnHUVKTYZdMovwipatNOefghq56rs****kxyz012789+/" --text "MyLkTaP3FaA7KOWjTmKkVjWjVzKjdeNvTnAjoH9iZOIvTeHbvD==" --keyword wctf2020
"""
import argparse
import base64
import itertools

STD_TABLE = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def encode_custom(plaintext: bytes, custom_table: str) -> str:
    if len(custom_table) != 64 or len(set(custom_table)) != 64:
        raise ValueError("自定义 Base64 码表必须为 64 个不重复字符")
    std_b64 = base64.b64encode(plaintext).decode("ascii")
    return std_b64.translate(str.maketrans(STD_TABLE, custom_table))


def decode_custom(ciphertext: str, custom_table: str) -> bytes:
    if len(custom_table) != 64 or len(set(custom_table)) != 64:
        raise ValueError("自定义 Base64 码表必须为 64 个不重复字符")
    std_b64 = ciphertext.strip().translate(str.maketrans(custom_table, STD_TABLE))
    return base64.b64decode(std_b64)


def solve_missing(ciphertext: str, template_table: str, keyword: str = "") -> list[tuple[str, str]]:
    stars = template_table.count("*")
    if len(template_table) != 64 or stars == 0:
        raise ValueError("模板码表总长须为 64 且至少包含一个 '*' 占位符")
    missing = [ch for ch in STD_TABLE if ch not in template_table]
    if len(missing) != stars:
        raise ValueError(f"缺失字符数 ({len(missing)}) 与 '*' 数量 ({stars}) 不一致")

    results: list[tuple[str, str]] = []
    for perm in itertools.permutations(missing):
        it = iter(perm)
        full_table = "".join(next(it) if ch == "*" else ch for ch in template_table)
        try:
            raw = decode_custom(ciphertext, full_table)
        except Exception:
            continue
        if all(32 <= b < 127 for b in raw):
            text = raw.decode("ascii")
            if not keyword or keyword.lower() in text.lower():
                results.append(("".join(perm), text))
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Base64 自定义换表编解码工具")
    parser.add_argument("--mode", choices=["encode", "decode", "solve-missing"], default="decode")
    parser.add_argument("--table", required=True, help="64 字符自定义码表（solve-missing 模式用 * 占位）")
    parser.add_argument("--text", required=True, help="输入文本（明文或密文）")
    parser.add_argument("--keyword", default="", help="solve-missing 模式下用于筛选输出的关键字")
    args = parser.parse_args()

    if args.mode == "encode":
        print(encode_custom(args.text.encode("utf-8"), args.table))
    elif args.mode == "decode":
        print(decode_custom(args.text, args.table).decode("utf-8", errors="replace"))
    else:
        hits = solve_missing(args.text, args.table, args.keyword)
        for fill, text in hits:
            print(f"[fill={fill}] {text}")


if __name__ == "__main__":
    main()
