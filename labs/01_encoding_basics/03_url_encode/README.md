# 1-3 · URL 编码与字符规律还原

- **题目来源**：《CTF那些事儿》第 1 章 1.1.9 节（p.53）
- **对应课件**：课件 P19–P22
- **附件清单**：`url.txt`
- **推荐工具**：CyberChef (`URL Decode`) + 人工观察分组规律

## 题目描述

打开 `url.txt`，先还原 URL 百分号编码，再结合 `flag{...}` 格式规律恢复原始 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

先对 `%HH` 做 URL 解码，得到 25 个字符。

</details>

<details>
<summary>提示 2</summary>

对照开头 `flag{` 与解出的前 5 个字符，看看每 5 个字符内部是如何分段逆序的。

</details>
