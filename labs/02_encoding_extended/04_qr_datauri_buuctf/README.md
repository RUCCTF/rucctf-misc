# 2-4 · 假程序与 Data URI 二维码（BUUCTF / CTF² `N种方法解决`）

- **题目来源**：BUUCTF / CTF² 公开真题 `N种方法解决`
- **对应课件**：课件 P36–P40、P47–P48
- **附件清单**：`N种方法解决.zip`
- **推荐工具**：文本编辑器 / `tools/文件观察器.html` / CyberChef / 手机或 QR Research 扫码

## 题目描述

解压 `N种方法解决.zip` 后得到一个看似可执行文件的附件，但它无法正常运行。请检查其真实内容并拿到 Flag。

## 分级提示

<details>
<summary>提示 1</summary>

不要被 `.exe` 后缀迷惑，直接用记事本或文件观察器打开查看开头。

</details>

<details>
<summary>提示 2</summary>

看到 `data:image/...;base64,...` 时，可在 CyberChef 执行 `From Base64` + `Render Image`，或存成 `.png` 后扫码。

</details>
