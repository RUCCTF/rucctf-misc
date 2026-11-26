# 3-5 · 课堂实战：拆解无后缀 ZIP（`helloctf.bin`）

- **题目来源**：课程实测样本（对应课件 P53）
- **对应课件**：课件 P50–P53
- **附件清单**：`helloctf.bin`
- **推荐工具**：010 Editor (`ZIP.bt`)、`tools/文件观察器.html`、或 `scripts/zip_inspect.py`

## 题目描述

对无后缀文件 `helloctf.bin`（312 B）完成完整分析流程：识别魔数 → 检查标志位与压缩方式 → 对照三大区域结构 → 改后缀解包读取内容。

## 分级提示

<details>
<summary>提示 1</summary>

开头 4 字节 `50 4B 03 04` 是 ZIP 本地文件头签名。

</details>

<details>
<summary>提示 2</summary>

运行 `python scripts/zip_inspect.py labs/03_file_format_and_magic/05_helloctf_bin/helloctf.bin` 对照输出与 010 Editor `ZIP.bt` 字段。

</details>
