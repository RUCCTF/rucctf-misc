# 课程 Python 3 配套脚本速查

所有脚本均已在 Python 3.12 环境下针对本仓库对应实验附件实测通过。

| 脚本 | 对应课件 | 功能说明 | 第三方依赖 | 快速运行示例 |
| --- | --- | --- | --- | --- |
| [crc32_crack.py](crc32_crack.py) | P60 | 1–4 字节小文件 CRC32 碰撞（默认演示 `3.zip` 的 `pass2.txt`） | 无（纯标准库） | `python scripts/crc32_crack.py --crc 0x96B1EAEF --len 4` |
| [b64_custom_table.py](b64_custom_table.py) | P31–P32 | Base64 自定义换表编解码，支持 `*` 缺失字符排列补全 | 无（纯标准库） | `python scripts/b64_custom_table.py --mode solve-missing --table "JASGBWcQPRXEFLbCDIlmnHUVKTYZdMovwipatNOefghq56rs****kxyz012789+/" --text "MyLkTaP3FaA7KOWjTmKkVjWjVzKjdeNvTnAjoH9iZOIvTeHbvD==" --keyword wctf2020` |
| [b64_stego.py](b64_stego.py) | P33–P35 | 提取多行 Base64 文本的填充位隐写信息 | 无（纯标准库） | `python scripts/b64_stego.py labs/02_encoding_extended/02_b64_stego/b64steg.txt` |
| [bits_to_qr.py](bits_to_qr.py) | P38 | 将 $N \times N$ 的 `0/1` 比特串渲染为二维码 PNG（装有 `cv2` 时自动扫码） | `pillow`（可选 `opencv-python`） | `python scripts/bits_to_qr.py labs/02_encoding_extended/03_qr_625bits_xctf/qrcode.txt -o qr_out.png` |
| [zip_inspect.py](zip_inspect.py) | P50–P56 | 查看 ZIP 的 `frFlags` / `deFlags`、压缩方式、CRC32、注释并给出攻击线索 | 无（纯标准库） | `python scripts/zip_inspect.py labs/04_zip_analysis_and_attacks/07_plaintext_bkcrack_store/store_kpa.zip` |
| [zip_fix_pseudo.py](zip_fix_pseudo.py) | P55–P56 | 一键清零 ZIP 数据区与目录区加密标志位 Bit 0，另存为 `*_fixed.zip` | 无（纯标准库） | `python scripts/zip_fix_pseudo.py labs/04_zip_analysis_and_attacks/01_zip_pseudo_encryption/pseudo_both_flags.zip` |
| [rar4_inspect.py](rar4_inspect.py) | P64–P70 | 逐块解析 RAR 4 标记/归档/文件/子块/结尾块，定位 `7A` 篡改与 `0x80`/`0x04` 伪加密位 | 无（纯标准库） | `python scripts/rar4_inspect.py labs/05_rar_analysis_and_attacks/02_rar4_header_repair/rar4_hidden_file.rar` |
