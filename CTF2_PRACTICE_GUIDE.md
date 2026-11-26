# CTF²（原 BUUCTF）课后在线刷题指引

- **官方平台网址**：<https://ctf2.dasctf.com>
- **平台说明**：原 BUUCTF 已进入归档模式，官方指定升级承接平台为 **CTF²**（由 DASCTF 支持，含长期公开题库、每日一题与赛事题库）。
- **关于附件获取**：CTF² 题库列表与附件接口均需登录后访问（未登录返回 `401 Authorization Required`），因此本仓库除已收录的 4 道经典 BUUCTF/CTF² 真题原件外，另整理下表供学生在登录 CTF² 后按题名搜索并在线提交 Flag。

---

## 按课程模块对应的 CTF² / 原 BUUCTF 经典 Misc 入门题单

> 提示：在 CTF² 公开题库中勾选 **Misc**（部分编码题也在 **Crypto** 分类下），按下方题名关键词检索即可。

| 对应课程模块 | 推荐题名 | 核心考点 | 本仓库是否已内置附件 |
| --- | --- | --- | --- |
| 模块 1 · 基础编码 | `[GXYCTF2019]CheckIn` | Base64 + ROT47 | 已内置（[labs/01_encoding_basics/04_checkin_buuctf](labs/01_encoding_basics/04_checkin_buuctf)） |
| 模块 1 · 基础编码 | `摩丝` / `萌萌哒的八戒` | 摩斯电码 / 猪圈密码等基础替换编码 | 建议登录 CTF² 在线做 |
| 模块 2 · 编码扩展 | `[WUSTCTF2020]B@se` | Base64 自定义换表 + 缺失字符补全 | 已内置（[labs/02_encoding_extended/01_b64_custom_table_buuctf](labs/02_encoding_extended/01_b64_custom_table_buuctf)） |
| 模块 2 · 编码扩展 | `[ACTF新生赛2020]base64隐写` | Base64 填充位隐写（可用 `scripts/b64_stego.py` 实操） | 建议登录 CTF² 在线做 |
| 模块 2 · 编码扩展 | `N种方法解决` | 错后缀 + Data URI Base64 转 PNG 二维码 | 已内置（[labs/02_encoding_extended/04_qr_datauri_buuctf](labs/02_encoding_extended/04_qr_datauri_buuctf)） |
| 模块 2 · 编码扩展 | `二维码` | 二维码扫描 + 图种分离 (`binwalk`/`foremost`) + 4 位密码爆破 | 建议登录 CTF² 在线做 |
| 模块 3 · 文件格式 | `乌镇峰会种图` | JPG 文件尾 `FF D9` 后追加文本 | 已内置（[labs/03_file_format_and_magic/03_wuzhen_jpg_tail_buuctf](labs/03_file_format_and_magic/03_wuzhen_jpg_tail_buuctf)） |
| 模块 3 · 文件格式 | `你竟然赶我走` / `大白` | 文件尾隐藏文本 / PNG 宽高修复（衔接下节课隐写） | 建议登录 CTF² 在线做 |
| 模块 4 · ZIP 伪加密 | `zip伪加密` | 修改 ZIP 目录区全局方式位标记（`09 00` → `00 00`） | 建议登录 CTF² 在线做（仓库 4-1 提供同考点实操） |
| 模块 4 · ZIP 伪加密 + 编码 | `[GXYCTF2019]佛系青年` | ZIP 伪加密 + 与佛论禅解码 | 建议登录 CTF² 在线做 |
| 模块 4 · ZIP 爆破 | `基础破解` | 4 位纯数字 ZIP 爆破 + Base64 解码 | 建议登录 CTF² 在线做 |
| 模块 4 · ZIP 爆破 + 伪加密 | `虚假的压缩包` | 伪加密 + 爆破综合排查 | 建议登录 CTF² 在线做 |
| 模块 4 · ZIP 明文攻击 | `[ACTF新生赛2020]明文攻击` | `ZipCrypto` 已知明文攻击（ARCHPR / bkcrack） | 建议登录 CTF² 在线做（仓库 4-6、4-7 提供双玩法实操） |
| 模块 5 · RAR 压缩包 | `rar` | RAR 4 位纯数字密码爆破（ARCHPR / rar2john） | 建议登录 CTF² 在线做 |
| 综合进阶（学完流量后） | `被嗅探的流量` / `数据包中的线索` | Wireshark HTTP 流量提取文件（衔接本仓库 4-2 原 `.pcapng`） | 建议登录 CTF² 在线做 |

---

## 给新生的刷题顺序建议

1. **课上 / 课后第一轮**：先按顺序做完本仓库 `labs/01` 到 `labs/05`，把工具（CyberChef、文件观察器、010 Editor、7-Zip、ARCHPR、bkcrack、Python 3 脚本）全部跑熟。
2. **CTF² 第二轮实战**：注册并登录 <https://ctf2.dasctf.com>，把上表中“建议登录 CTF² 在线做”的题目逐个打卡提交 Flag，熟悉真实赛场的 Flag 格式校验与独立排查流程。
