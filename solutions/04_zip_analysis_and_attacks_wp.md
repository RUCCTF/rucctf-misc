# 模块 4 · ZIP 压缩包分析与攻击 完整题解

---

## 4-1 `01_zip_pseudo_encryption`（课程自制实操样本，对应课件 P55–P56）

- **实测诊断**：
  ```bash
  python scripts/zip_inspect.py labs/04_zip_analysis_and_attacks/01_zip_pseudo_encryption/pseudo_dir_only.zip
  python scripts/zip_inspect.py labs/04_zip_analysis_and_attacks/01_zip_pseudo_encryption/pseudo_both_flags.zip
  ```
  - `pseudo_dir_only.zip`：`frFlags = 0x0000`（偶）、`deFlags = 0x0001`（奇）。WinRAR/Bandizip 弹密码框，7-Zip 可直接解；在 010 Editor `ZIP.bt` 中将 `deFlags` 改为 `0` 保存即可解压。
  - `pseudo_both_flags.zip`：`frFlags = 0x0001`（奇）、`deFlags = 0x0001`（奇）。WinRAR 与 7-Zip 均弹密码框；需将两处最低位均清零（或运行 `python scripts/zip_fix_pseudo.py`）。
- **Flag**：
  - `pseudo_dir_only.zip` → `LAB{zip_pseudo_dir_flag_cleared}`
  - `pseudo_both_flags.zip` → `LAB{zip_pseudo_both_flags_cleared}`

---

## 4-2 `02_bank_card_bruteforce`（世安杯 / 《CTF那些事儿》1-5，课件 P58）

- **解法**：
  1. 零基础直接练习压缩包爆破时，使用已预提取的 `flag.zip`（若需练习流量提取，可在 Wireshark 打开 `银行卡里的秘密.pcapng` → 过滤 `http` → 文件 → 导出对象 → HTTP 导出 `flag.zip`，197 B）。
  2. 先用 `zip_inspect.py` 确认 `frFlags=0x0801`、`deFlags=0x0801`；清零标志位后解压失败，排除伪加密。
  3. 结合题名“银行卡”联想 **6 位纯数字**。ARCHPR 选“暴力”，范围仅勾数字，长度 `6–6`（开始于/结束于清空），毫秒级跑出密码 **`234789`**。
  4. 解压读取 `flag.txt`。
- **Flag**：`flag{EFAERF4Q37FGgfEFG784AFE4jieRG}`

---

## 4-3 `03_zippy_mask_attack`（《CTF那些事儿》1-5 `zippy.zip`，课件 P58）

- **解法**：
  1. 题面提示 `手机号还记得吗？139????????`。
  2. ARCHPR 攻击类型选“掩码”，范围仅勾数字，掩码填 `139????????`（注意掩码模式下长度页失效），跑出密码 **`13976978234`**。
  3. 解压得到 `flag.txt`（内容为假提示 `hahahaha`）和 `fl4g.zip`（188 B）。
  4. 用 `zip_inspect.py` 或 010 Editor 检查 `fl4g.zip`：`frFlags = 01 00`、`deFlags = 01 00`、`Method = Store (0)`，是双伪加密（且因为 Store 未加密，Hex 视图里直接可见 `fl4g.txt` 明文）。清除两处 Bit 0 后正常解压出 `fl4g.txt`。
- **Flag**：`flag{776436619b908a3b40525301c4bf2934}`

---

## 4-4 `04_custom_charset_dict`（《CTF那些事儿》1-5 `你需要一个字典.zip`）

- **解法**：
  1. 题面说明密码由 `abcdefg` 中 6 个字母组成，可能大小写混合（举例 `cAeGfb`）。
  2. ARCHPR 选“暴力” → 范围勾“用户定义” → 填入 `abcdefgABCDEFG`（区分大小写）→ 长度 `6–6`（或用 Python 生成 7 选 6 不重复排列+大小写字典共 $5040 \times 64 = 322,560$ 条走字典攻击）。
  3. 恢复密码 **`fbAGCd`**，解压读取 `flag.txt`。
- **Flag**：`flag{850be042-05b3-49a7-bcb9-4d3fda7ed691}`

---

## 4-5 `05_crc32_collision`（《CTF那些事儿》1-5 `3.zip` & `108.zip`，课件 P60）

### 主例题 `3.zip`

1. 用 `zip_inspect.py` 查看 `3.zip`：
   - `pass1.txt`：5 B，`CRC32 = 0x397E0355`
   - `pass2.txt`：4 B，`CRC32 = 0x96B1EAEF`
   - `pass3.txt`：5 B，`CRC32 = 0x73FCC42D`
2. 4 字节 `pass2.txt` 直接运行配套脚本：
   ```bash
   python scripts/crc32_crack.py --crc 0x96B1EAEF --len 4
   ```
   命中 **`-_-#`**。
3. 5 字节 `pass1.txt` 和 `pass3.txt` 建议用 CRC32 逆向工具（如 `theonlypwner/crc32` 扩展版）快速反推（或缩窄字符集）：
   - `pass1.txt` → **`6u9ku`**
   - `pass3.txt` → **`h0rs3`**
4. 拼接解压密码 **`6u9ku-_-#h0rs3`** 解压 `3.zip`，得到内层 `4.zip`、`hint.txt`（`A state of USA。`）与 `4.txt`（古典维吉尼亚/多表替换密文，此处作为压缩包密码还原后的拓展，课堂重点落在成功还原 `6u9ku-_-#h0rs3` 并解压 `3.zip`）。

### 进阶挑战 `108.zip`（2018 央企大赛）

1. 包含 6 个 6 字节文件 `1.txt`–`6.txt`（CRC32 分别为 `0x8CFCB81C`、`0x145383D1`、`0x86F17134`、`0x3A9EB11A`、`0x7C07412C`、`0x15B89588`）和 31 字节 `flag.txt`。
2. 逐个 CRC32 逆向得 6 段明文：`passwo` + `rdisCl` + `assica` + `lencry` + `ptioni` + `shint6` = `passwordisClassicalencryptionishint6`。
3. 以 **`Classicalencryptionishint6`** 为密码解压 `flag.txt`，得 `]cX^r:X\jXiV`jVm\ipV`ek\ijk`e^t`。
4. 所有 ASCII 字符整体移位 `+9`（ASCII 凯撒移位）得明文。
- **`108.zip` Flag**：`flag{Caesar_is_very_intersting}`

---

## 4-6 `06_plaintext_archpr_tetris`（《CTF那些事儿》1-5 `ex.zip`，课件 P62 案例 A）

- **解法**：
  1. 外层 `ex.zip`（`Method = AES-256`，明文攻击无效）先弱口令爆破得密码 **`123456`**，解压出 `Tetris.java`（8,304 B，CRC `0x1E67120B`）与加密包 `Tetris.zip`。
  2. 7-Zip 查看 `Tetris.zip`：内含同名同 CRC 的 `Tetris.java`（`Size=8304`、`Packed=2548`、`Method = ZipCrypto Deflate`）和 `flag.zip`。
  3. **构造明文 ZIP**：将 `Tetris.java` 用 **360 压缩**默认无密码压缩为 ZIP（确认其压缩后大小应为 `2548 - 12 = 2536 B`）。
  4. **发起明文攻击**：
     - ARCHPR 选“明文”模式，载入重命名后的加密包（如 `Tetris-o.zip`）与明文压缩包（`Tetris.zip`）；看到恢复出 3 段密钥后**手动点停止**，另存为 `Tetris-o_decrypted.zip`。
     - （或用 `bkcrack -C Tetris-o.zip -c Tetris.java -P plain.zip -p Tetris.java` 更快恢复 3 段密钥并用 `-U` 改密解压。）
  5. 解压 `Tetris-o_decrypted.zip` 得 `flag.zip`，该包存在伪加密（修改 `frFlags` 与 `deFlags` 清零 Bit 0 后解压），对其中的 Base62 字符串解码得最终 Flag。
- **Flag**：`flag{ca7b3196-c213-45e2-8adf-677f91521caa}`（来源：《CTF那些事儿》p.186）

---

## 4-7 `07_plaintext_bkcrack_store`（课程自制实操样本，对应课件 P62 案例 B）

- **附件核验信息（`store_kpa.zip`）**：
  - 全部条目均为真实 **`ZipCrypto Store`**（原始密码设为强口令 `BkCr@ck_Lab#2026`，模拟无法暴力爆破的场景；其对应 3 段内部密钥为 **`05c7a604 aae4316a 5f87df1f`**）。
  - `banner.png`：`Size = 1123 B`，`Packed = 1135 B`，前 16 字节为标准固定 PNG 头 `89504E470D0A1A0A0000000D49484452`。
  - `notes.docx`：`Size = 932 B`，`Packed = 944 B`，无注释标准 ZIP/DOCX，开头偏移 `0` 为 `504B0304`，结尾 EOCD 起始偏移 = `932 - 22 = 910`，前 8 字节为 `504B050600000000`。
  - `flag.txt`：`Size = 38 B`，`Packed = 50 B`。
- **两条可选攻击路径（均无需知道原密码）**：
  - **路径 A（利用 PNG 16 字节固定头）**：
    ```bash
    bkcrack -C store_kpa.zip -c banner.png -x 0 89504E470D0A1A0A0000000D49484452
    ```
  - **路径 B（利用 DOCX 头 4 B + 尾 EOCD 8 B，严格复现 P62 案例 B）**：
    ```bash
    bkcrack -C store_kpa.zip -c notes.docx -x 0 504B0304 -x 910 504B050600000000
    ```
- **导出 Flag**：
  ```bash
  bkcrack -C store_kpa.zip -k 05c7a604 aae4316a 5f87df1f -c flag.txt -d flag.txt
  ```
- **Flag**：`LAB{zipcrypto_store_bkcrack_success}`
