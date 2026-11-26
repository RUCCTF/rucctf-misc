# 3-1 · 文件签名与错后缀识别（picoCTF `extensions`）

- **题目来源**：picoCTF 2019 · Forensics `extensions`
- **对应课件**：课件 P46–P48
- **附件清单**：`flag.txt`
- **推荐工具**：`tools/文件观察器.html` 或 010 Editor / HxD

## 题目描述

打开 `flag.txt` 看到一堆乱码，它真的是纯文本文件吗？查看其文件头签名并恢复正确格式。

## 分级提示

<details>
<summary>提示 1</summary>

把 `flag.txt` 拖入 `tools/文件观察器.html`，看开头前 8 个十六进制字节。

</details>

<details>
<summary>提示 2</summary>

`89 50 4E 47 0D 0A 1A 0A` 是 PNG 图片的固定签名，复制一份改名为 `.png` 打开。

</details>
