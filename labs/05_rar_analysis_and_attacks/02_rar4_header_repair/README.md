# 5-2 · RAR 4 文件头修复：找回“消失”的文件

- **题目来源**：课程实操样本（基于 `RAR课堂样本.rar` 按课件 P69 构造）
- **对应课件**：课件 P69
- **附件清单**：`rar4_hidden_file.rar`
- **推荐工具**：010 Editor (`RAR.bt`) / HxD、7-Zip、配套脚本 `scripts/rar4_inspect.py`

## 题目描述

用 7-Zip 打开 `rar4_hidden_file.rar` 只能看到一个文件 `a.txt`，但文件体积暗示后面还有内容。请定位被篡改的文件头块类型并修复，找回隐藏的第二个文件。

## 分级提示

<details>
<summary>提示 1</summary>

运行 `python scripts/rar4_inspect.py` 或在 010 Editor 中查看 `a.txt` 数据之后的下一个块。

</details>

<details>
<summary>提示 2</summary>

RAR 4 的正常文件头类型是 `0x74`，若被改为 `0x7A`（子块），解压器会跳过显示该文件；将偏移 `0x40` 改回 `74` 保存再解压。

</details>
