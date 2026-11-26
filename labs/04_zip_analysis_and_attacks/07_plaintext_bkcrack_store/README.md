# 4-7 · ZIP 已知明文攻击（玩法 2：`ZipCrypto Store` + `bkcrack`）

- **题目来源**：课程自制实操样本（严格对应课件 P61–P62 案例 B，Flag 前缀 `LAB{...}`）
- **对应课件**：课件 P61–P62
- **附件清单**：`store_kpa.zip`
- **推荐工具**：7-Zip / `scripts/zip_inspect.py`、`bkcrack`（<https://github.com/kimci86/bkcrack/releases>）

## 题目描述

`store_kpa.zip` 设置了高强度密码无法暴力爆破，且没有给你任何外部明文文件。请先检查包内各文件的加密存储方式，利用文件格式固有字节凑齐 ≥12 字节已知明文，用 `bkcrack` 还原 3 段密钥并直接导出 `flag.txt`。

## 分级提示

<details>
<summary>提示 1</summary>

先运行 `python scripts/zip_inspect.py labs/04_zip_analysis_and_attacks/07_plaintext_bkcrack_store/store_kpa.zip`，确认全部条目为 `Method = Store (0)` 且非 AES（即 `ZipCrypto Store`）。

</details>

<details>
<summary>提示 2</summary>

路径 A（PNG 固定头 16 B）：对 `banner.png` 直接使用偏移 `0` 的 16 字节固定头 `89504E470D0A1A0A0000000D49484452`。

</details>

<details>
<summary>提示 3</summary>

路径 B（DOCX 头尾拼 12 B，同课件 P62 案例 B）：`notes.docx` 原始大小 `932 B`，偏移 `0` 为 `504B0304`，结尾 EOCD 偏移 `932 - 22 = 910` 处为连续 8 字节 `504B050600000000`。

</details>
