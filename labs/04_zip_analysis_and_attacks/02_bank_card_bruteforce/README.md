# 4-2 · ZIP 暴力破解：结合题名定范围（世安杯《银行卡里的秘密》）

- **题目来源**：世安杯 CTF / 《CTF那些事儿》第 1 章 1.5.2 节（p.174，课件 P58 例 1）
- **对应课件**：课件 P57–P58
- **附件清单**：`flag.zip`（已从流量包预提取，供零 Wireshark 基础直接练习爆破）、`银行卡里的秘密.pcapng`（原题流量包，供选修练习 Wireshark HTTP 导出对象）
- **推荐工具**：010 Editor / `scripts/zip_inspect.py`、ARCHPR 4.54（或 `fcrackzip`）、可选 Wireshark

## 题目描述

题目名《银行卡里的秘密》，目标为解开加密压缩包 `flag.zip` 并读取其中的 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

先排除伪加密（清零标志位无法解出有效内容）。

</details>

<details>
<summary>提示 2</summary>

从题名“银行卡”联想密码特征：**6 位纯数字**；在 ARCHPR 选“暴力”，范围仅勾数字，长度 `6–6`，爆破前清空“开始于/结束于”。

</details>
