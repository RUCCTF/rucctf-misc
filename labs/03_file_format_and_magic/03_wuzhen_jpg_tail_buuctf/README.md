# 3-3 · JPG 文件尾隐写（BUUCTF / CTF² `乌镇峰会种图`）

- **题目来源**：BUUCTF / CTF² 公开真题 `乌镇峰会种图`
- **对应课件**：课件 P47–P48
- **附件清单**：`乌镇峰会种图.jpg`
- **推荐工具**：`tools/文件观察器.html`、010 Editor、或 `strings` / PowerShell

## 题目描述

这是一张能正常打开的 JPG 图片，但真正的 Flag 藏在图片字节的结尾处。

## 分级提示

<details>
<summary>提示 1</summary>

JPG 文件以 `FF D8 FF` 开头、以 `FF D9` 结尾；看图软件读到 `FF D9` 就会停止，忽略后面的附加字节。

</details>

<details>
<summary>提示 2</summary>

直接拉到文件末尾或在文本/十六进制视图中搜索 `flag{`。

</details>
