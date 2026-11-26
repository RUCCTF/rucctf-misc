#!/usr/bin/env python3
"""
01 比特串转二维码图片脚本（对应课件第 38 页）
将 N×N 个 '0'/'1' 字符（如 625 字符 -> 25×25）渲染为带白边静区的 PNG 二维码，
若安装了 OpenCV (cv2) 还会自动尝试识别二维码内容。

用法示例：
  python bits_to_qr.py ../labs/02_encoding_extended/03_qr_625bits_xctf/qrcode.txt -o qr_out.png
"""
import argparse
import math
from PIL import Image


def render_bits_to_qr(bits: str, out_path: str, scale: int = 10, border: int = 4, invert: bool = False) -> None:
    clean = "".join(ch for ch in bits if ch in "01")
    side = math.isqrt(len(clean))
    if side * side != len(clean) or side == 0:
        raise ValueError(f"比特长度 {len(clean)} 不是完全平方数，无法排成正方形矩阵")

    img_size = (side + 2 * border) * scale
    img = Image.new("L", (img_size, img_size), 255)
    pixels = img.load()

    black_char = "0" if invert else "1"
    for idx, ch in enumerate(clean):
        if ch == black_char:
            r, c = divmod(idx, side)
            y0, x0 = (r + border) * scale, (c + border) * scale
            for dy in range(scale):
                for dx in range(scale):
                    pixels[x0 + dx, y0 + dy] = 0

    img.save(out_path)
    print(f"[+] 已生成 {side}x{side} 二维码图像 -> {out_path} ({img_size}x{img_size}px)")

    try:
        import cv2  # type: ignore

        cv_img = cv2.imread(out_path)
        text, _, _ = cv2.QRCodeDetector().detectAndDecode(cv_img)
        if text:
            print(f"[+] OpenCV 自动扫码结果: {text}")
        else:
            print("[!] 未自动扫出内容，可尝试加 --invert 反转黑白或用手机/QR Research 扫描。")
    except ImportError:
        print("[i] 未安装 opencv-python，请直接用手机或 QR Research 扫描生成的图片。")


def main() -> None:
    parser = argparse.ArgumentParser(description="将 0/1 比特矩阵渲染为二维码 PNG 图片")
    parser.add_argument("input", help="包含 0/1 字符的文本文件")
    parser.add_argument("-o", "--output", default="qr_out.png", help="输出 PNG 路径，默认 qr_out.png")
    parser.add_argument("--scale", type=int, default=10, help="每个模块放大像素倍数，默认 10")
    parser.add_argument("--border", type=int, default=4, help="四周静区白边模块数，默认 4")
    parser.add_argument("--invert", action="store_true", help="反转 0/1 黑白映射（默认 1=黑、0=白）")
    args = parser.parse_args()

    with open(args.input, "r", encoding="utf-8", errors="ignore") as f:
        bits = f.read()
    render_bits_to_qr(bits, args.output, args.scale, args.border, args.invert)


if __name__ == "__main__":
    main()
