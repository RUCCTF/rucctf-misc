# 1-4 · Base64 与 ROT47（BUUCTF / CTF² `[GXYCTF2019]CheckIn`）

- **题目来源**：BUUCTF / CTF² 公开真题 `[GXYCTF2019]CheckIn`
- **对应课件**：课件 P14–P23
- **附件清单**：`CheckIn.txt`
- **推荐工具**：CyberChef (`From Base64`、`ROT47`)

## 题目描述

分析 `CheckIn.txt` 中的字符串，逐层解码获取 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

末尾有 `==` 填充，第一步先做标准 Base64 解码。

</details>

<details>
<summary>提示 2</summary>

解码后包含大量可见 ASCII 标点符号，尝试覆盖 94 个可打印字符的 `ROT47`。

</details>
