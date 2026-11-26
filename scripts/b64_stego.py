#!/usr/bin/env python3
"""
Base64 隐写提取脚本（对应课件第 33–35 页）
原理：含 '=' 的 Base64 行末尾有 2 位（1 个 '='）或 4 位（2 个 '='）补位比特，
正常解码会丢弃这些位；将其与标准重编码结果对比即可还原隐藏比特流。

用法示例：
  python b64_stego.py ../labs/02_encoding_extended/02_b64_stego/b64steg.txt
"""
import argparse
import base64

B64_TABLE = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/"


def extract_b64_stego(lines: list[str]) -> bytes:
    bin_bits: list[str] = []
    for raw_line in lines:
        line = raw_line.strip()
        if not line:
            continue
        equal_num = line.count("=")
        if equal_num == 0:
            continue
        # 方式：直接取等号前一位在 Base64 字符表中的索引低 2/4 位，或与重编码做差
        re_encoded = base64.b64encode(base64.b64decode(line)).decode("ascii")
        diff = B64_TABLE.index(line[-(equal_num + 1)]) - B64_TABLE.index(re_encoded[-(equal_num + 1)])
        bin_bits.append(bin(diff)[2:].zfill(equal_num * 2))

    bitstream = "".join(bin_bits)
    out = bytearray()
    for i in range(0, len(bitstream) - len(bitstream) % 8, 8):
        byte_val = int(bitstream[i : i + 8], 2)
        out.append(byte_val)
    return bytes(out)


def main() -> None:
    parser = argparse.ArgumentParser(description="提取多行 Base64 文本中的填充位隐写信息")
    parser.add_argument("file", help="包含 Base64 密文行的文本文件路径")
    args = parser.parse_args()

    with open(args.file, "r", encoding="utf-8", errors="ignore") as f:
        result = extract_b64_stego(f.readlines())

    cleaned = result.rstrip(b"\x00")
    print("Raw bytes :", repr(result))
    print("Decoded   :", cleaned.decode("utf-8", errors="replace"))


if __name__ == "__main__":
    main()
