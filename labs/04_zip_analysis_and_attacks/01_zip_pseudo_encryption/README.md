# 4-1 · ZIP 伪加密实战（单目录位与双标志位）

- **题目来源**：课程自制实操样本（严格对应课件 P55–P56，Flag 前缀 `LAB{...}`）
- **对应课件**：课件 P54–P56
- **附件清单**：`pseudo_dir_only.zip`（仅目录区改奇）、`pseudo_both_flags.zip`（数据区与目录区均改奇）
- **推荐工具**：010 Editor (`ZIP.bt`)、7-Zip / WinRAR、配套脚本 `scripts/zip_inspect.py` 与 `scripts/zip_fix_pseudo.py`

## 题目描述

两份压缩包打开时都会触发密码提示，但它们其实并没有真正加密。请分别对比 WinRAR/Bandizip 与 7-Zip 的表现差异，并用 010 Editor 修复标志位后解压。

## 分级提示

<details>
<summary>提示 1</summary>

先用 `python scripts/zip_inspect.py` 观察两份文件里 `frFlags` 与 `deFlags` 的奇偶性。

</details>

<details>
<summary>提示 2</summary>

将所有为奇数的加密标志位最低位（Bit 0）清零（如 `01 00 → 00 00`）保存，若能正常解出可读文件即为伪加密。

</details>
