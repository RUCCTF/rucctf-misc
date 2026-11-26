# 4-4 · 自定义字符集与字典攻击（《你需要一个字典.zip》）

- **题目来源**：《CTF那些事儿》第 1 章 1.5.2 节（p.175–176）
- **对应课件**：课件 P57
- **附件清单**：`你需要一个字典.zip`
- **推荐工具**：ARCHPR 4.54（用户定义字符集，或 Python 生成专属字典后走字典模式）

## 题目描述

题面提示：**“我只记得密码是由 `abcdefg` 中不重复的 6 个字母随机排列组成的，但其中是不是有某些字母转为了大写，我已经记不得了。密码举例：`cAeGfb`。”**

## 分级提示

<details>
<summary>提示 1</summary>

方法 A：ARCHPR 选“暴力” → 范围勾“用户定义” → 填入 `abcdefgABCDEFG`（区分大小写）→ 长度 `6–6`。

</details>

<details>
<summary>提示 2</summary>

方法 B：用 Python `itertools.permutations` + 大小写组合生成 `322,560` 条精准字典文件，再喂给 ARCHPR 字典模式。

</details>
