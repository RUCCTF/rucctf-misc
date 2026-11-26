# 2-2 · Base64 填充位隐写

- **题目来源**：攻防世界 / 《CTF那些事儿》第 1 章 1.1.1 节（p.43）
- **对应课件**：课件 P33–P35
- **附件清单**：`b64steg.txt`
- **推荐工具**：Python 3 + 配套脚本 `scripts/b64_stego.py`

## 题目描述

`b64steg.txt` 看似只是一段普通英文的 Base64 逐行编码，请找出隐藏在末尾补位中的秘密信息。

## 分级提示

<details>
<summary>提示 1</summary>

随机挑一行带 `=` 的密文，先 Base64 解码再按标准表重新编码，观察等号前的那个字符是否变了。

</details>

<details>
<summary>提示 2</summary>

1 个 `=` 可藏 2 bit，2 个 `=` 可藏 4 bit；运行 `python scripts/b64_stego.py labs/02_encoding_extended/02_b64_stego/b64steg.txt` 验证你的理解。

</details>
