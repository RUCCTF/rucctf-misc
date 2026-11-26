# 1-1 · Hex 与 ASCII 还原

- **题目来源**：《CTF那些事儿》第 1 章 1.1.0 节（p.39，原创例题）
- **对应课件**：课件 P06–P11
- **附件清单**：`ascii.txt`
- **推荐工具**：CyberChef (`From Hex`) 或 Python 3

## 题目描述

打开 `ascii.txt`，识别这段字符串的编码方式并还原出 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

观察字符范围：是否只出现 `0–9` 与 `a–f`，且总长度为偶数？

</details>

<details>
<summary>提示 2</summary>

每两位十六进制数代表 1 个 ASCII 字节（例如 `66` 对应 `f`）。

</details>
