# 1-5 · 多层混合编码（CyberChef 综合练习）

- **题目来源**：《CTF那些事儿》第 1 章 1.1.13 节（p.59–63）
- **对应课件**：课件 P18、P23
- **附件清单**：`easyencode.txt`
- **推荐工具**：CyberChef（推荐先手动辨别每层特征，再体验 `Magic` 魔法棒）

## 题目描述

打开 `easyencode.txt`，利用 CyberChef 逐层剥离多层编码与压缩，找到 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

开头 `H4sI` 是 Base64 编码后的数据，解码出的前两字节 `1F 8B` 是 Gzip 魔数。

</details>

<details>
<summary>提示 2</summary>

Gunzip 解压后仅含大写字母与 `2–7` 且末尾有 `====`，属于 Base32。

</details>

<details>
<summary>提示 3</summary>

Base32 解出以 `synt{` 开头，对照 `flag{` 做一个经典的字母移位（ROT13）。

</details>
