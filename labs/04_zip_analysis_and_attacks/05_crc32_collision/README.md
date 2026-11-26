# 4-5 · ZIP CRC32 小文件碰撞（`3.zip` 与进阶 `108.zip`）

- **题目来源**：《CTF那些事儿》第 1 章 1.5.3 节（p.180–181，课件 P59–P60；`108.zip` 源自 2018 央企大赛）
- **对应课件**：课件 P59–P60
- **附件清单**：`3.zip`（主案例：含 4–5 B 小文件 `pass1.txt`、`pass2.txt`、`pass3.txt`）、`108.zip`（进阶挑战：含 6 个 6 B 小文件 + 古典移位）
- **推荐工具**：7-Zip / `scripts/zip_inspect.py`、Python 3 配套脚本 `scripts/crc32_crack.py`（5–6 字节推荐搭配 `theonlypwner/crc32` 逆向工具）

## 题目描述

观察 `3.zip` 中各个小文件的大小与明文 CRC32，逐个反推明文碎片并拼接为压缩包解压密码。完成 `3.zip` 后可挑战进阶题 `108.zip`。

## 分级提示

<details>
<summary>提示 1</summary>

先运行 `python scripts/zip_inspect.py labs/04_zip_analysis_and_attacks/05_crc32_collision/3.zip` 读取三个 `pass*.txt` 的长度与 CRC32。

</details>

<details>
<summary>提示 2</summary>

对 4 字节的 `pass2.txt` 直接运行：`python scripts/crc32_crack.py --crc 0x96B1EAEF --len 4`。

</details>

<details>
<summary>提示 3</summary>

`108.zip` 解出 `flag.txt` 后是一串可打印乱码，留意明文碎片里 `Classicalencryption` 的提示（ASCII 凯撒移位）。

</details>
