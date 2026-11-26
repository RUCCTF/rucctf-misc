# 模块 1 · 基础编码 完整题解

---

## 1-1 `01_ascii_hex`（《CTF那些事儿》1-1 `ascii.txt`）

- **附件内容**：`666c61677b68656c6c6f5f41534349495f3636367d`
- **解法**：仅含 `0-9` 和 `a-f` 且长度为偶数（42 字符 = 21 字节），按两位一组 Hex 转 ASCII（CyberChef：`From Hex`，或 Python `bytes.fromhex(...).decode()`）。
- **Flag**：`flag{hello_ASCII_666}`

---

## 1-2 `02_bases_picoctf`（picoCTF 2019 `Bases`）

- **核心密文**：`bDNhcm5fdGgzX3IwcDM1`
- **解法**：标准 Base64 解码得 `l3arn_th3_r0p35`，按题面要求套上 `picoCTF{...}` 格式。
- **Flag**：`picoCTF{l3arn_th3_r0p35}`

---

## 1-3 `03_url_encode`（《CTF那些事儿》1-1 `url.txt`）

- **附件内容**：`%61%6c%66%7b%67%79%72%63%74%70%72%67%6f%70%61%69%5f%79%5f%73%73%61%65%7d%79`
- **解法**：
  1. URL 解码得 `alf{gyrctprgopai_y_ssae}y`（25 字符）。
  2. 对照 `flag{...}` 规律：每 5 字符一组，前 3 字符逆序 + 后 2 字符逆序：
     - `alf{g` → `fla` + `g{`
     - `yrctp` → `cry` + `pt`
     - `rgopa` → `ogr` + `ap`
     - `i_y_s` → `y_i` + `s_`
     - `sae}y` → `eas` + `y}`
- **Flag**：`flag{cryptograpy_is_easy}`（注：原题单词拼写即如此，缺一个 `h`）

---

## 1-4 `04_checkin_buuctf`（BUUCTF / CTF² `[GXYCTF2019]CheckIn`）

- **附件内容**：`dikqTCpfRjA8fUBIMD5GNDkwMjNARkUwI0BFTg==`
- **解法**：
  1. Base64 解码得 `v)*L*_F0<}@H0>F49023@FE0#@EN`。
  2. 密文包含大量可打印符号且长度与 Flag 接近，做 **ROT47** 解码（CyberChef：`ROT47`）。
- **Flag**：`GXY{Y0u_kNow_much_about_Rot}`（在 BUUCTF/CTF² 提交时通常换为 `flag{Y0u_kNow_much_about_Rot}`）

---

## 1-5 `05_easyencode_cyberchef`（《CTF那些事儿》1-1 `easyencode.txt`）

- **附件内容**：`H4sIAHFmCmEC/w3IQRKAIAgAwEeJ3jo0YZghZNoU/v8hucdVgRc8OipAofSLxNLG3HS3L3J+0gr95Gzz8WBWAocV8BYbXcto4kNdph9Qm9W9SAAAAA==`
- **解法**（推荐在 CyberChef 中连续点击魔法棒 `Magic`，或手动串联）：
  1. `From Base64`：开头字节为 `1F 8B 08`，这是 **Gzip** 魔数（`H4sI` 是 Base64 编码 Gzip 流的经典特征）。
  2. `Gunzip` 解压得 `ON4W45D3GM4G6MTPGNYHCLLSOFYXELJUHA4TKLJYGNYDILLOG43DQ4DRNYZTOMZSN56Q====`（仅大写字母 + `2-7` + `====`，典型 Base32）。
  3. `From Base32` 得 `synt{38o2o3pq-rqqr-4895-83p4-n768pqn3732o}`。
  4. `ROT13` 得明文（`synt` → `flag`）。
- **Flag**：`flag{38b2b3cd-edde-4895-83c4-a768cda3732b}`
