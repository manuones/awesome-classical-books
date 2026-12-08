# 参与贡献（Contributing）

欢迎一起把更多值得当代人读懂的中国古籍，打磨成经得起细品的「精译 + 精排 + 珍稀历史配图」开源电子书！

## 您可以这样参与

1. **勘误与润色（最欢迎！）**
   - 阅读过程中若发现译文误植、古今地名考订瑕疵、注释疏漏或标点问题，欢迎直接提 Issue 或对 `books/<book-slug>/data/*.json` 提交 Pull Request。
2. **增补更珍稀的公版老照片 / 古地图**
   - 若您手头或公开馆藏中有更贴合某段原文的 1949 年前实拍旧影、方志版画或金石拓片，欢迎在 Issue 中附上公版出处链接（Wikimedia Commons / Internet Archive / NLC / NDL / Gallica 等）。
3. **推荐或共建下一本古籍**
   - 制作新书前，请先阅读 [《古籍新读 · 精排与编校规范》](./docs/TYPESETTING_SPEC.md)，确保满足纯现代雅致散文、专名紧随弹窗注释、真实公版配图（每段 ≤ 2 幅、无图号前缀）与 EPUB 3 全项校验标准。
   - 每本新书请在 `books/<book-slug>/` 下提供：
     - `README.md`（书目简介、目录、字数与图版统计）
     - `CREDITS.md`（全部公版图源溯源表）
     - `covers/`（封面预览图）
     - `data/`（精译章节 JSON）
     - `scripts/`（轻量化构建与图文映射脚本）
   - 成品 `.epub` 体积较大，统一通过 GitHub Releases 分发，请勿直接提交至 Git 主分支。
