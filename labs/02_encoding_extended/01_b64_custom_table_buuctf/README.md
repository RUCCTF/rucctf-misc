# 2-1 · Base64 自定义换表（BUUCTF / CTF² `[WUSTCTF2020]B@se`）

- **题目来源**：BUUCTF / CTF² 公开真题 `[WUSTCTF2020]B@se`
- **对应课件**：课件 P31–P32
- **附件清单**：`attachment.txt`
- **推荐工具**：Python 3 + 配套脚本 `scripts/b64_custom_table.py`

## 题目描述

`attachment.txt` 给出了自定义码表 Base64 密文和一张残缺的 64 字符码表（缺少 4 个字符），请补全码表并还原 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

先对比标准 64 字符 Base64 表，找出 `****` 处缺失的是哪 4 个字符。

</details>

<details>
<summary>提示 2</summary>

4 个字符只有 `4! = 24` 种排列，可直接调用 `scripts/b64_custom_table.py --mode solve-missing` 遍历筛选可读明文。

</details>
