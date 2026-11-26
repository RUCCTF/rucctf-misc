# 5-1 · RAR 4 顺序块结构对照

- **题目来源**：课程实测样本（`RAR课堂样本.rar`，对应课件 P64–P68）
- **对应课件**：课件 P64–P68
- **附件清单**：`RAR课堂样本.rar`
- **推荐工具**：010 Editor (`RAR.bt`)、7-Zip、配套脚本 `scripts/rar4_inspect.py`

## 题目描述

用 010 Editor（`RAR.bt`）与配套脚本逐块解析 `RAR课堂样本.rar` 的 5 个顺序块（`0x72` 标记块、`0x73` 归档头、两个 `0x74` 文件头、`0x7B` 结尾块），建立 RAR 4 字节级直觉。

## 分级提示

<details>
<summary>提示 1</summary>

运行 `python scripts/rar4_inspect.py labs/05_rar_analysis_and_attacks/01_rar4_structure_sample/RAR课堂样本.rar`。

</details>

<details>
<summary>提示 2</summary>

注意观察每个文件数据是紧跟在对应 `0x74` 文件头之后的，这与 ZIP 的“末尾集中目录”模型完全不同。

</details>
