# CTF Misc 入门实验仓库（Lab 01：编码、文件分析与压缩包破解）

本仓库为高校大一零基础新生 CTF Misc（安全杂项）入门培训配套实验库，严格对应课程课件《Misc 第一节：编码、文件与 ZIP/RAR 进阶》（72 页），涵盖 **5 大模块、25 组实操实验、7 个可直接运行的 Python 3 脚本、1 个离线文件观察器**，以及 **CTF²（原 BUUCTF）在线平台进阶刷题清单**。

---

## 目录结构

```text
ctf-misc-lab01/
├── README.md                    # 仓库说明与学习路线
├── CTF2_PRACTICE_GUIDE.md       # CTF² (https://ctf2.dasctf.com) 课后在线刷题清单
├── tools/
│   └── 文件观察器.html           # 零安装离线十六进制 / 魔数 / Base64 查看器
├── scripts/                     # 课程配套 Python 3 实用脚本（全部实测可运行）
├── labs/                        # 学生实验区（仅含题面、附件与分级提示，不含 Flag 剧透）
│   ├── 01_encoding_basics/
│   ├── 02_encoding_extended/
│   ├── 03_file_format_and_magic/
│   ├── 04_zip_analysis_and_attacks/
│   └── 05_rar_analysis_and_attacks/
└── solutions/                   # 教师完整题解与 SHA-256 核验清单（发布学生仓前可单独拆分）
```

---

## 实验地图（对应课件 5 大模块）

### 模块 1 · 基础编码（课件 P03–P28）

| 编号 | 实验目录 | 考点 | 来源 | 预估难度 |
| --- | --- | --- | --- | --- |
| 1-1 | [labs/01_encoding_basics/01_ascii_hex](labs/01_encoding_basics/01_ascii_hex) | Hex → ASCII | 《CTF那些事儿》1-1 | 入门 |
| 1-2 | [labs/01_encoding_basics/02_bases_picoctf](labs/01_encoding_basics/02_bases_picoctf) | Base64 解码与 Flag 包装 | picoCTF 2019 (`Bases`) | 入门 |
| 1-3 | [labs/01_encoding_basics/03_url_encode](labs/01_encoding_basics/03_url_encode) | URL 百分号解码 + 简单换位 | 《CTF那些事儿》1-1 | 入门 |
| 1-4 | [labs/01_encoding_basics/04_checkin_buuctf](labs/01_encoding_basics/04_checkin_buuctf) | Base64 + ROT47 | BUUCTF / CTF² (`[GXYCTF2019]CheckIn`) | 入门 |
| 1-5 | [labs/01_encoding_basics/05_easyencode_cyberchef](labs/01_encoding_basics/05_easyencode_cyberchef) | 多层编码（Base64 + Gzip + Base32 + ROT13） | 《CTF那些事儿》1-1 | 简单 |

### 模块 2 · 编码扩展（课件 P29–P44）

| 编号 | 实验目录 | 考点 | 来源 | 预估难度 |
| --- | --- | --- | --- | --- |
| 2-1 | [labs/02_encoding_extended/01_b64_custom_table_buuctf](labs/02_encoding_extended/01_b64_custom_table_buuctf) | Base64 自定义换表 + 缺失 4 字符补全 | BUUCTF / CTF² (`[WUSTCTF2020]B@se`) | 简单 |
| 2-2 | [labs/02_encoding_extended/02_b64_stego](labs/02_encoding_extended/02_b64_stego) | Base64 填充位隐写提取 | 攻防世界 / 《CTF那些事儿》1-1 | 简单 |
| 2-3 | [labs/02_encoding_extended/03_qr_625bits_xctf](labs/02_encoding_extended/03_qr_625bits_xctf) | 625 位 01 比特串还原 25×25 二维码 | XCTF 萌新赛 (`qrcode`) | 入门 |
| 2-4 | [labs/02_encoding_extended/04_qr_datauri_buuctf](labs/02_encoding_extended/04_qr_datauri_buuctf) | 错后缀文本 + Data URI Base64 转 PNG 二维码 | BUUCTF / CTF² (`N种方法解决`) | 入门 |
| 2-5 | [labs/02_encoding_extended/05_jsfuck_and_ook](labs/02_encoding_extended/05_jsfuck_and_ook) | JSFuck / Ook! / Short Ook! / Brainfuck | 《CTF那些事儿》1-1 / 2019 广东省强网杯 | 简单 |

### 模块 3 · 文件格式与魔数（课件 P45–P48、P53）

| 编号 | 实验目录 | 考点 | 来源 | 预估难度 |
| --- | --- | --- | --- | --- |
| 3-1 | [labs/03_file_format_and_magic/01_extensions_picoctf](labs/03_file_format_and_magic/01_extensions_picoctf) | PNG 魔数识别与修改错误后缀 | picoCTF 2019 (`extensions`) | 入门 |
| 3-2 | [labs/03_file_format_and_magic/02_first_grep_picoctf](labs/03_file_format_and_magic/02_first_grep_picoctf) | 文本关键词搜索 (`grep` / `Select-String`) | picoCTF 2019 (`First Grep`) | 入门 |
| 3-3 | [labs/03_file_format_and_magic/03_wuzhen_jpg_tail_buuctf](labs/03_file_format_and_magic/03_wuzhen_jpg_tail_buuctf) | JPG 文件尾 `FF D9` 后附加数据 | BUUCTF / CTF² (`乌镇峰会种图`) | 入门 |
| 3-4 | [labs/03_file_format_and_magic/04_glory_garden_picoctf](labs/03_file_format_and_magic/04_glory_garden_picoctf) | 大图尾部可打印字符串检索 | picoCTF 2019 (`Glory of the Garden`) | 入门 |
| 3-5 | [labs/03_file_format_and_magic/05_helloctf_bin](labs/03_file_format_and_magic/05_helloctf_bin) | 无后缀 ZIP 魔数与结构拆解 | 课程样本 (`helloctf.bin`，P53) | 入门 |

### 模块 4 · ZIP 压缩包分析与攻击（课件 P49–P62）

| 编号 | 实验目录 | 考点 | 来源 | 预估难度 |
| --- | --- | --- | --- | --- |
| 4-1 | [labs/04_zip_analysis_and_attacks/01_zip_pseudo_encryption](labs/04_zip_analysis_and_attacks/01_zip_pseudo_encryption) | ZIP 伪加密（单目录位 + 双标志位） | 课程自制实操样本（对应 P55–P56） | 入门 |
| 4-2 | [labs/04_zip_analysis_and_attacks/02_bank_card_bruteforce](labs/04_zip_analysis_and_attacks/02_bank_card_bruteforce) | 6 位纯数字暴力破解（含预提取 `flag.zip` 与原 `.pcapng`） | 世安杯 / 《CTF那些事儿》1-5（P58） | 入门 |
| 4-3 | [labs/04_zip_analysis_and_attacks/03_zippy_mask_attack](labs/04_zip_analysis_and_attacks/03_zippy_mask_attack) | 手机号掩码攻击 (`139????????`) + 内层伪加密 | 《CTF那些事儿》1-5（P58） | 简单 |
| 4-4 | [labs/04_zip_analysis_and_attacks/04_custom_charset_dict](labs/04_zip_analysis_and_attacks/04_custom_charset_dict) | 自定义字符集 / 字典攻击 | 《CTF那些事儿》1-5 | 简单 |
| 4-5 | [labs/04_zip_analysis_and_attacks/05_crc32_collision](labs/04_zip_analysis_and_attacks/05_crc32_collision) | 小文件 CRC32 碰撞拼密码（`3.zip` + 进阶 `108.zip`） | 《CTF那些事儿》1-5 / 2018 央企大赛（P60） | 简单–中等 |
| 4-6 | [labs/04_zip_analysis_and_attacks/06_plaintext_archpr_tetris](labs/04_zip_analysis_and_attacks/06_plaintext_archpr_tetris) | `ZipCrypto Deflate` 已知完整文件攻击（ARCHPR / bkcrack） | 《CTF那些事儿》1-5（P62 案例 A） | 中等 |
| 4-7 | [labs/04_zip_analysis_and_attacks/07_plaintext_bkcrack_store](labs/04_zip_analysis_and_attacks/07_plaintext_bkcrack_store) | `ZipCrypto Store` PNG 头 / DOCX 头尾部分明文攻击（bkcrack） | 课程自制实操样本（对应 P62 案例 B） | 中等 |

### 模块 5 · RAR 压缩包分析与攻击（课件 P63–P71）

| 编号 | 实验目录 | 考点 | 来源 | 预估难度 |
| --- | --- | --- | --- | --- |
| 5-1 | [labs/05_rar_analysis_and_attacks/01_rar4_structure_sample](labs/05_rar_analysis_and_attacks/01_rar4_structure_sample) | RAR 4 顺序块结构解析（72/73/74/7B） | 课程原样本（`RAR课堂样本.rar`，P65–P68） | 入门 |
| 5-2 | [labs/05_rar_analysis_and_attacks/02_rar4_header_repair](labs/05_rar_analysis_and_attacks/02_rar4_header_repair) | RAR 4 文件头修复（`7A → 74` 找回隐藏文件） | 课程实操样本（对应 P69） | 简单 |
| 5-3 | [labs/05_rar_analysis_and_attacks/03_rar4_pseudo_encryption](labs/05_rar_analysis_and_attacks/03_rar4_pseudo_encryption) | RAR 4 伪加密（文件头 `0x04` 与归档头 `0x80`） | 课程实操样本（对应 P70） | 简单 |

---

## 环境与工具准备

- **零安装即可开始（模块 1–3）**：
  - 浏览器打开 [tools/文件观察器.html](tools/文件观察器.html)（离线查看十六进制、魔数与文本）
  - CyberChef 在线版：<https://gchq.github.io/CyberChef/>
- **Python 3（模块 2、4、5 脚本运行）**：
  - Python 3.10+；仅 `scripts/bits_to_qr.py` 需要 Pillow（`pip install pillow`），可选 `opencv-python` 自动扫码；其余 6 个脚本均**零第三方依赖**。
- **压缩包与二进制分析工具（模块 4–5）**：
  - **010 Editor**（推荐提前联网在 Template Repository 安装 `ZIP.bt`、`RAR.bt`、`PNG.bt`）或免费替代 **HxD**
  - **7-Zip**（用于查看 `Method` 区分 `AES-256` / `ZipCrypto Deflate` / `ZipCrypto Store`）
  - **ARCHPR 4.54**（Windows 压缩包暴力/掩码/字典/明文攻击，支持 ZIP 与 RAR 4，不支持 RAR 5）
  - **bkcrack**（<https://github.com/kimci86/bkcrack/releases>，用于 `ZipCrypto` 部分明文与完整明文攻击）

---

## 教师推送到 GitHub 的建议

1. **版权与仓库可见性**：
   - 本仓库包含部分来自《CTF那些事儿》随书配套资源的例题附件（已在各题 `README.md` 与 `solutions/VERIFICATION_MANIFEST.json` 中明确标注）。若直接原样推送至 GitHub，建议设为 **Private（私有仓库）** 供校内社团/班级学员克隆练习；若需公开仓库，请先移除标注为教材随书附件的目录，仅保留开源赛题（picoCTF / BUUCTF / XCTF）与课程自制实操样本。
2. **防止学生提前看答案（可选双分支发布）**：
   - 当前 `main` 分支包含完整的 `solutions/` 方便教师核验；发布给学生前，可以一键切出不含 `solutions/` 的学生分支：
     ```bash
     git checkout -b student-labs
     git rm -r solutions/
     git commit -m "Publish student labs without solutions"
     ```
   - 推送时把 `student-labs` 设为默认分支，或课后再合并/开放 `solutions/`。
