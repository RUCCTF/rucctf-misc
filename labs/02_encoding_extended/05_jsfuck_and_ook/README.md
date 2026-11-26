# 2-5 · 趣味编码合集（JSFuck / Ook! / Short Ook!）

- **题目来源**：《CTF那些事儿》第 1 章 1.1.11–1.1.12 节（p.55–59，含 2019 广东省强网杯 `txt.txt`）
- **对应课件**：课件 P41–P43
- **附件清单**：`Shellcode.txt`（JSFuck）、`ook_example.txt`（Ook! 热身）、`short_ook_example.txt`（Short Ook! 热身）、`txt.txt`（进阶：2019 广东省强网杯）
- **推荐工具**：浏览器开发者工具 Console（F12）或 Node.js、在线 Ook!/Brainfuck 解码器

## 题目描述

分别识别四份文件对应的特殊编码并还原其中的明文或 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

`Shellcode.txt` 仅含 `[]()!+` 六种符号，属于 JSFuck；注意还原出来的字符串里还有 `\x..` 十六进制转义。

</details>

<details>
<summary>提示 2</summary>

`txt.txt` 是 5 位一组的 `0/1/2` 三元串，可把 `0/1/2` 替换成 `.`、`!`、`?`（Short Ook!），解出一层 Brainfuck 后再运行一次。

</details>
