# 4-6 · ZIP 已知明文攻击（玩法 1：完整明文 `Tetris.zip`）

- **题目来源**：《CTF那些事儿》第 1 章 1.5.4 节（p.183–186，课件 P61–P62 案例 A）
- **对应课件**：课件 P61–P62
- **附件清单**：`ex.zip`（外层弱口令加密包）、`Tetris.java`（同内容明文文件）
- **推荐工具**：7-Zip、ARCHPR 4.54（或 `bkcrack`）、360 压缩 / WinRAR、010 Editor

## 题目描述

先解开外层 `ex.zip` 得到加密包 `Tetris.zip`，再利用手头已知明文 `Tetris.java` 对 `Tetris.zip` 发起已知明文攻击，最终取得 `flag.zip` 中的 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

外层 `ex.zip` 是 `AES-256` 加密，先按常见弱口令爆破解压出 `Tetris.zip`。

</details>

<details>
<summary>提示 2</summary>

用 7-Zip 查看 `Tetris.zip` 中的 `Tetris.java`：确认算法为 `ZipCrypto Deflate`、`Packed Size = 2548 B`（无密码重压后的大小应吻合 `2548 - 12 = 2536 B`，原书实测用 360 压缩默认选项即可对齐）。

</details>

<details>
<summary>提示 3</summary>

ARCHPR 找到 3 段密钥后通常不会自动停止，需手动点“停止”并保存为 `*_decrypted.zip`；解出的 `flag.zip` 还有一层伪加密与 Base62 编码。

</details>
