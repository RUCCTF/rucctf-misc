# 模块 5 · RAR 压缩包分析与攻击 完整题解

---

## 5-1 `01_rar4_structure_sample`（课件 P65–P68 课堂原样本 `RAR课堂样本.rar`）

- **分析命令**：
  ```bash
  python scripts/rar4_inspect.py labs/05_rar_analysis_and_attacks/01_rar4_structure_sample/RAR课堂样本.rar
  ```
- **完整 5 块结构对照**：
  1. `0x0000`：`MARK_HEAD (0x72)`，7 B，`52 61 72 21 1A 07 00`（RAR 4 魔数）
  2. `0x0007`：`MAIN_HEAD (0x73)`，13 B，`HEAD_FLAGS = 0x0000`
  3. `0x0014`：`FILE_HEAD (0x74)`，37 B + 5 B 数据，`a.txt` → **`HELLO`**
  4. `0x003E`：`FILE_HEAD (0x74)`，37 B + 4 B 数据，`b.txt` → **`MISC`**
  5. `0x0067`：`ENDARC_HEAD (0x7B)`，7 B，`C4 3D 7B 00 40 07 00`

---

## 5-2 `02_rar4_header_repair`（课程实操样本，对应课件 P69）

- **现象**：用 7-Zip / WinRAR 打开 `rar4_hidden_file.rar` 时，只能看到 `a.txt`（`HELLO`），看不到第二个文件。
- **诊断**：运行 `python scripts/rar4_inspect.py labs/05_rar_analysis_and_attacks/02_rar4_header_repair/rar4_hidden_file.rar`（或在 010 Editor 中运行 `RAR.bt`），可见 Block #4（偏移 `0x003E`）包含文件名 `b.txt`，但偏移 **`0x0040`** 的 `HEAD_TYPE` 被篡改为 **`7A`**（子块）。
- **修复**：在 010 Editor / HxD 中将偏移 `0x0040` 由 `7A` 改回 **`74`** 并保存，重新解压即可找回隐藏文件 `b.txt`。
- **实测还原结果**：`a.txt` = `HELLO`，`b.txt` = **`MISC`**

---

## 5-3 `03_rar4_pseudo_encryption`（课程实操样本，对应课件 P70）

两份样本分别对应 RAR 4 的两处伪加密标志位（7-Zip 实测分别报错 `Headers Error` 与 `Cannot open the file as archive`）：

1. **`rar4_pseudo_file_flag.rar`（文件头伪加密）**：
   - 运行 `rar4_inspect.py` 定位到 Block #3 (`a.txt`) 偏移 **`0x0017`** 处 `HEAD_FLAGS` 低字节 Bit 2 (`0x04`) 被置位（`04 80`）。
   - 用十六进制编辑器将偏移 `0x0017` 从 `04` 改回 **`00`** 保存，正常解压出 `a.txt` (`HELLO`) 与 `b.txt` (`MISC`)。
2. **`rar4_pseudo_archive_flag.rar`（归档头伪加密）**：
   - 运行 `rar4_inspect.py` 定位到 Block #2 (`MAIN_HEAD`) 偏移 **`0x000A`** 处 `HEAD_FLAGS` 低字节 Bit 7 (`0x80`) 被置位（`80 00`）。
   - 用十六进制编辑器将偏移 `0x000A` 从 `80` 改回 **`00`** 保存，正常解压出 `a.txt` (`HELLO`) 与 `b.txt` (`MISC`)。
