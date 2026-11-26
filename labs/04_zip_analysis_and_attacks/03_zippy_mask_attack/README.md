# 4-3 · ZIP 掩码攻击与内层伪加密（《zippy.zip》）

- **题目来源**：《CTF那些事儿》第 1 章 1.5.2 节原创例题（p.177，课件 P58 例 2）
- **对应课件**：课件 P57–P58、P55–P56
- **附件清单**：`zippy.zip`
- **推荐工具**：ARCHPR 4.54（掩码模式）、010 Editor (`ZIP.bt`) 或 `scripts/zip_inspect.py`

## 题目描述

题面提示：**“手机号还记得吗？139????????”**。请利用掩码攻击解压外层压缩包，并继续排查解压后的内层文件找出真正 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

在 ARCHPR 中将攻击类型设为“掩码”，范围仅勾数字，掩码框填 `139????????`（注意掩码模式下“长度”选项卡失效）。

</details>

<details>
<summary>提示 2</summary>

外层解压后的 `flag.txt` 是假提示，重点检查内层的 `fl4g.zip` 是否存在伪加密。

</details>
