# 模块 2 · 编码扩展 完整题解

---

## 2-1 `01_b64_custom_table_buuctf`（BUUCTF / CTF² `[WUSTCTF2020]B@se`）

- **题目给定**：
  - 密文：`MyLkTaP3FaA7KOWjTmKkVjWjVzKjdeNvTnAjoH9iZOIvTeHbvD==`
  - 残缺码表：`JASGBWcQPRXEFLbCDIlmnHUVKTYZdMovwipatNOefghq56rs****kxyz012789+/`
- **解法**：
  1. 对比标准 64 字符 Base64 表，发现缺失 4 个字符：`j`、`u`、`3`、`4`。
  2. 4 个字符的全排列只有 $4! = 24$ 种，运行配套脚本：
     ```bash
     python scripts/b64_custom_table.py --mode solve-missing \
       --table "JASGBWcQPRXEFLbCDIlmnHUVKTYZdMovwipatNOefghq56rs****kxyz012789+/" \
       --text "MyLkTaP3FaA7KOWjTmKkVjWjVzKjdeNvTnAjoH9iZOIvTeHbvD==" \
       --keyword wctf2020
     ```
  3. 填入 `3u4j` 或 `34uj` 均得到语义通顺的完整 Flag。
- **Flag**：`wctf2020{base64_1s_v3ry_e@sy_and_fuN}`（在 BUUCTF/CTF² 提交时通常为 `flag{base64_1s_v3ry_e@sy_and_fuN}`）

---

## 2-2 `02_b64_stego`（攻防世界 / 《CTF那些事儿》1-1 `b64steg.txt`）

- **特征识别**：多行标准 Base64 文本，把第 2 行解码后再标准重编码，末尾 `=` 前一个字符会变化（`V=` 变回 `U=`），确认存在 Base64 补位隐写。
- **解法**：运行配套脚本：
  ```bash
  python scripts/b64_stego.py labs/02_encoding_extended/02_b64_stego/b64steg.txt
  ```
- **实测输出**：`Base_sixty_four_point_five`
- **Flag**：`flag{Base_sixty_four_point_five}`

---

## 2-3 `03_qr_625bits_xctf`（XCTF 萌新赛 `qrcode`）

- **特征识别**：`qrcode.txt` 长度为 **625 字节**，仅由 `0` 和 `1` 组成；$\sqrt{625} = 25$，对应 Version 2 二维码（$25 \times 25$ 模块，对应课件 P38）。
- **解法**：运行配套脚本生成 PNG 并扫码：
  ```bash
  python scripts/bits_to_qr.py labs/02_encoding_extended/03_qr_625bits_xctf/qrcode.txt -o qr_out.png
  ```
- **Flag**：`flag{bin_2_qrcode}`

---

## 2-4 `04_qr_datauri_buuctf`（BUUCTF / CTF² `N种方法解决`）

- **解法**：
  1. 解压 `N种方法解决.zip` 得到 `KEY.exe`（3,870 B），无法直接运行。
  2. 用文本编辑器或 [tools/文件观察器.html](../tools/文件观察器.html) 查看开头，发现是纯文本 Data URI：`data:image/jpg;base64,iVBORw0KGgo...`（实际上 Base64 解码后的 `89 50 4E 47` 是 PNG 图片）。
  3. 去掉前缀 `data:image/jpg;base64,`，把剩余 Base64 解码存为 `.png`（或在浏览器地址栏/HTML `<img>` 中直接打开显示），得到一张 133×133 的二维码图片。
  4. 扫描二维码（若自动识别困难，四周加白边放大即可）得内容 `KEY{dca57f966e4e4e31fd5b15417da63269}`。
- **Flag**：`KEY{dca57f966e4e4e31fd5b15417da63269}`（在 BUUCTF/CTF² 提交为 `flag{dca57f966e4e4e31fd5b15417da63269}`）

---

## 2-5 `05_jsfuck_and_ook`（《CTF那些事儿》1-1 趣味编码合集）

1. **`Shellcode.txt`（JSFuck）**：
   - 全文仅含 `[]()!+` 六种字符。
   - 浏览器按 `F12` 打开 Console（或用 `node`）求值，输出一段包含十六进制转义的 JS 代码：
     `var flag = "\x66\x6c\x61\x67\x7b\x4e\x69\x68\x61\x6f\x5f\x4a\x53\x66\x2a\x2a\x4b\x7d";`
   - 将 `\x..` 转回 ASCII 得 **`flag{Nihao_JSf**K}`**。
2. **`ook_example.txt` & `short_ook_example.txt`（热身）**：
   - 使用在线工具（<https://www.splitbrain.org/services/ook>）或 Brainfuck/Ook 解释器解码：
   - `ook_example.txt` → **`OOK`**
   - `short_ook_example.txt` → **`Hello world`**
3. **`txt.txt`（2019 广东省强网杯，进阶）**：
   - 文件为 5 位一组的 `0/1/2` 三元串，将 `0 → .`、`1 → !`、`2 → ?` 替换为 Short Ook!。
   - 第一层 Short Ook! 解码出一段标准 Brainfuck 代码；再运行 Brainfuck 解释器得：
     `lalala,wo shi mai bao de xiao hang jia.flag{08277716193eda6c592192966e9d6f39} ni neng cai dao ta me?`
   - **Flag**：`flag{08277716193eda6c592192966e9d6f39}`
