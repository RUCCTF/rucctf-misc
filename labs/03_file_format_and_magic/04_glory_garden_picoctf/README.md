# 3-4 · 大图可打印字符串检索（picoCTF `Glory of the Garden`）

- **题目来源**：picoCTF 2019 · Forensics `Glory of the Garden`
- **对应课件**：课件 P47–P48
- **附件清单**：`garden.jpg`
- **推荐工具**：010 Editor、Linux `strings`、`tools/文件观察器.html`

## 题目描述

检查 `garden.jpg`（约 2.2 MB）中隐藏的可打印字符串，找到 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

先检查 JPG 文件尾 `FF D9` 之后是否附加了文本提示。

</details>

<details>
<summary>提示 2</summary>

命令行可直接执行 `strings garden.jpg | grep picoCTF`。

</details>
