# 3-2 · 快速文本搜索（picoCTF `First Grep`）

- **题目来源**：picoCTF 2019 · General Skills `First Grep`
- **对应课件**：课件 P45–P48
- **附件清单**：`file`
- **推荐工具**：PowerShell `Select-String`、Linux `grep`、或 `tools/文件观察器.html` 搜索栏

## 题目描述

在无后缀文件 `file` 的大量干扰字符中快速定位以 `picoCTF{` 开头的 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

Windows PowerShell 可运行：`Select-String -Path .\file -Pattern "picoCTF"`。

</details>

<details>
<summary>提示 2</summary>

Linux / Git Bash 可运行：`grep -a "picoCTF{" file`。

</details>
