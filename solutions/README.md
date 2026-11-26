# 教师题解与核验总览

本目录存放全部 **25 组实验** 的完整解题步骤、实测 Flag 与校验清单（[VERIFICATION_MANIFEST.json](VERIFICATION_MANIFEST.json)）。

## 分模块题解目录

1. [01_encoding_basics_wp.md](01_encoding_basics_wp.md) —— 模块 1：基础编码（5 题）
2. [02_encoding_extended_wp.md](02_encoding_extended_wp.md) —— 模块 2：编码扩展（5 题）
3. [03_file_format_and_magic_wp.md](03_file_format_and_magic_wp.md) —— 模块 3：文件格式与魔数（5 题）
4. [04_zip_analysis_and_attacks_wp.md](04_zip_analysis_and_attacks_wp.md) —— 模块 4：ZIP 压缩包分析与攻击（7 题）
5. [05_rar_analysis_and_attacks_wp.md](05_rar_analysis_and_attacks_wp.md) —— 模块 5：RAR 压缩包分析与攻击（3 题）

## 推送 GitHub 前给教师的注意事项

- **防剧透**：若希望学生先独立完成，可从 `main` 切出 `student-labs` 分支并执行 `git rm -r solutions/` 后再把 `student-labs` 推给学生。
- **版权边界**：标注为《CTF那些事儿》第 1 章配套例题的文件仅建议用于校内教学私有仓库（GitHub Private Repo）；公开仓库请保留 picoCTF / BUUCTF / XCTF 与标注为“课程自制实操样本”（Flag 前缀 `LAB{...}`）的实验。
