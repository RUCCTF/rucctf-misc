# 5-3 · RAR 4 两处伪加密标志位排查

- **题目来源**：课程实操样本（基于 `RAR课堂样本.rar` 按课件 P70 构造）
- **对应课件**：课件 P70
- **附件清单**：`rar4_pseudo_file_flag.rar`（文件头伪加密）、`rar4_pseudo_archive_flag.rar`（归档头伪加密）
- **推荐工具**：010 Editor (`RAR.bt`) / HxD、7-Zip、配套脚本 `scripts/rar4_inspect.py`

## 题目描述

两份 RAR 4 压缩包均无法直接打开或报文件头错误，请分别定位并清除它们的伪加密标志位，恢复其中的明文文件。

## 分级提示

<details>
<summary>提示 1</summary>

运行 `python scripts/rar4_inspect.py` 检查归档头（`0x73`）的 `HEAD_FLAGS` Bit 7 (`0x80`) 与文件头（`0x74`）的 `HEAD_FLAGS` Bit 2 (`0x04`)。

</details>

<details>
<summary>提示 2</summary>

在十六进制编辑器中将对应位置的 `04` 或 `80` 清零改回 `00` 保存，再用 7-Zip / WinRAR 验证解压。

</details>
