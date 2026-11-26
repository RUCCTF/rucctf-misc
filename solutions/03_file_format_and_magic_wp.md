# 模块 3 · 文件格式与魔数 完整题解

---

## 3-1 `01_extensions_picoctf`（picoCTF 2019 `extensions`）

- **解法**：
  1. 用 [tools/文件观察器.html](../tools/文件观察器.html) 或 010 Editor 查看 `flag.txt` 开头字节：`89 50 4E 47 0D 0A 1A 0A`（PNG 签名）。
  2. 将文件复制并改扩展名为 `flag.png`，直接打开图片读取画面中的 Flag。
- **Flag**：`picoCTF{now_you_know_about_extensions}`

---

## 3-2 `02_first_grep_picoctf`（picoCTF 2019 `First Grep`）

- **解法**：
  - Windows PowerShell：`Select-String -Path .\file -Pattern "picoCTF"`
  - Linux / macOS：`grep -a "picoCTF{" file`
  - 或在 [tools/文件观察器.html](../tools/文件观察器.html) 中搜索 `picoCTF{`（偏移 3501）。
- **Flag**：`picoCTF{grep_is_good_to_find_things_bf6aec61}`

---

## 3-3 `03_wuzhen_jpg_tail_buuctf`（BUUCTF / CTF² `乌镇峰会种图`）

- **解法**：
  1. 图片文件头为 `FF D8 FF`（JPEG），拉到文件末尾找到 JPEG 结束标记 `FF D9`（偏移 `0x51B9`，即第 20921 字节）。
  2. `FF D9` 之后紧跟明文字符串，直接用记事本/010 Editor/PowerShell 检索 `flag{` 即可读出。
- **Flag**：`flag{97314e7864a8f62627b26f3f998c37f1}`

---

## 3-4 `04_glory_garden_picoctf`（picoCTF 2019 `Glory of the Garden`）

- **解法**：
  1. 同样检查 JPEG 结尾 `FF D9`（偏移 2,295,132）后的尾部附加文本。
  2. 使用 `strings garden.jpg | grep picoCTF` 或在文件观察器末尾查看，偏移 2,295,150 处直接出现明文提示 `Here is a flag "picoCTF{...}"`。
- **Flag**：`picoCTF{more_than_m33ts_the_3y35a97d3bB}`

---

## 3-5 `05_helloctf_bin`（课件 P53 课堂实战样本）

- **解法**：
  1. 打开无后缀样本 `helloctf.bin`（312 B），开头字节 `50 4B 03 04` 为标准 ZIP 文件签名。
  2. 运行 `python scripts/zip_inspect.py labs/03_file_format_and_magic/05_helloctf_bin/helloctf.bin`，可看到两个条目：`helloctf/` 和 `helloctf/hello.txt`（`frFlags=0x0000`、`deFlags=0x0000`、`Method=Store (0)`、原始大小 12 B）。
  3. 改后缀为 `.zip` 直接解压，读取 `helloctf/hello.txt`。
- **实测输出**：`misc is fun.`
