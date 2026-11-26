# 2-3 · 625 位 01 比特串还原二维码（XCTF 萌新赛 `qrcode`）

- **题目来源**：XCTF 萌新赛公开真题 `qrcode`
- **对应课件**：课件 P36–P38
- **附件清单**：`qrcode.txt`
- **推荐工具**：Python 3 (`pillow`) + 配套脚本 `scripts/bits_to_qr.py`（或文本替换成黑白方块后手机扫码）

## 题目描述

`qrcode.txt` 只有 625 个 `0` 和 `1`，请将它排成正方形矩阵还原为二维码并扫出 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

`625 = 25 × 25`，恰好对应 Version 2 二维码的边长。

</details>

<details>
<summary>提示 2</summary>

运行 `python scripts/bits_to_qr.py labs/02_encoding_extended/03_qr_625bits_xctf/qrcode.txt -o qr_out.png` 生成带静区白边的图片后扫码。

</details>
