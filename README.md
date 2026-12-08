<div align="center">

# 古籍新读 · Awesome Classical Books

**用 AI 将传世古籍精译为雅致现代散文，以出版级工艺重新精排，佐以真实公版古图与百年前实拍旧影的开源电子书库。**

[![Content License: CC BY-SA 4.0](https://img.shields.io/badge/Content-CC%20BY--SA%204.0-8C6239.svg)](./LICENSE-CONTENT)
[![Code License: MIT](https://img.shields.io/badge/Code-MIT-4A6B5D.svg)](./LICENSE)
[![Format: EPUB 3](https://img.shields.io/badge/Format-EPUB%203%20%2F%20Kindle%20KFX-2C3E50.svg)](./docs/TYPESETTING_SPEC.md)
[![Fonts: OFL 1.1](https://img.shields.io/badge/Fonts-Noto%20Serif%20SC%20%2B%20LXGW%20WenKai-6B6257.svg)](./docs/TYPESETTING_SPEC.md)

[书库目录](#-已出版书目) · [精排实景预览](#-精排实景预览) · [精排六大准则](#-为什么重点做精排) · [阅读器使用指南](#-阅读与导入指南) · [选书路线图](#-后续选书路线图) · [参与贡献](./CONTRIBUTING.md)

</div>

---

## 为什么做这个项目？

很多传世古籍其实极具可读性——它们记述了四百年前的万里山川、市井风物与古人心境。然而今天想在电子阅读器上舒舒服服读完一本古书，往往只有两种选择：要么是模糊难辨的扫描影印 PDF，要么是毫无排版美感、夹杂生涩文言的粗糙 TXT。

**Awesome Classical Books（古籍新读）** 希望探索第三种可能：
- **让古书真正好读**：以 AI 协助逐句核校原刊善本，改写为**克制、流畅、零信息删节的现代雅致散文**，去掉文言隔阂，保留古人风骨。
- **重点把「精排」做到极致**：面向 Kindle 墨水屏（同时原生兼容 Apple Books、微信读书、Kobo 与 KOReader）逐像素打磨字体、行距、卷扉页、弹窗注释与图文节奏。
- **用真实百年旧影唤醒山川**：拒绝廉价配图，深入世界各地公版数字馆藏，为书中走过的每一座山、每一座塔、每一条江配上**清代原刊舆图**与 **1860s–1930s 早期实拍黑白老照片**。

---

## 📚 已出版书目

> 成品 `.epub` 体积较大（含高清历史旧影与子集化双字体），统一托管于本仓库的 **GitHub Releases**，点击对应书目即可免费下载。

| 书名 | 原著作者 | 分册 | 字数 | 弹窗注释 | 历史图版 | 详情与下载 |
|---|---|---|---:|---:|---:|---|
| **《五岳游草》** | 〔明〕王士性 | 上、下两册（全九卷三十四篇） | 111,481 字 | 784 条 | **371 幅**（康熙原刊舆图 28 幅 + 1868–1938 实拍旧影与明清古画碑拓 343 幅） | [书目详情](./books/wuyue-youcao/README.md) · [下载 v1.0.0](https://github.com/manuones/awesome-classical-books/releases/tag/v1.0.0) |

<p align="center">
  <img src="./assets/previews/wuyue_covers_showcase.jpg" alt="五岳游草上下册复古手绘水粉封面" width="92%"/>
</p>

---

## ✨ 精排实景预览

以首部书目《五岳游草》为例，展示真实 EPUB 3 在墨水屏与高分屏上的版式效果（思源宋体正文 + 霞鹜文楷标题与图注 + 专名紧随红色弹窗注释 + 康熙原刊舆图与 1906–1909 柏石曼摄影）：

<p align="center">
  <img src="./assets/previews/wuyue_typesetting_preview.jpg" alt="五岳游草精排实景预览" width="96%"/>
</p>

---

## 🖋️ 为什么重点做「精排」？

本仓库所有收录书目均严格遵循 [《古籍新读 · 精排与编校规范》](./docs/TYPESETTING_SPEC.md) 的六大准则：

1. **纯现代雅致散文**：不夹杂文言原文，不放剧透式章首提要框，仅保留克制的时空锚点；自然短段，告别墨水屏上的「文字墙」。
2. **专名紧随的原生弹窗注释**：注释上标 `[N]` 紧贴在被解释的专名之后（绝不堆砌在句尾），采用标准 EPUB 3 `epub:type="noteref"` / `aside` 语义，Kindle / Apple Books / 微信读书轻点即弹。
3. **真实公版史料配图**：只收录明清原刊木刻舆图、1860s–1940s 早期实拍黑白旧影与传世古画碑拓（绝不用 AI 伪造老照片、绝不混入当代旅游照），每本书附完整公版溯源表 `CREDITS.md`。
4. **考究的图文节奏**：去掉机械的「图一、图二」编号前缀；每幅图紧随对应景点段落，脚本强制约束**每段最多不超过 2 幅图**，图文呼吸张弛有度。
5. **开源双字体子集化内嵌**：正文内嵌**思源宋体**，标题、卷扉页与图注内嵌**霞鹜文楷**，按全书实际字集自动子集化，兼顾纸书级质感与轻量体积。
6. **100% 自动化质检**：每本 EPUB 出包前均通过 XML 良构性、注释 1 对 1 闭环、图片完整性、独立 UUID 与 Send to Kindle 体积合规校验。

---

## 📱 阅读与导入指南

- **Kindle（最推荐）**：
  1. 从 [Releases](../../releases) 下载 `.epub` 文件，通过 [Send to Kindle 网页端](https://www.amazon.com/sendtokindle) 或 Kindle App 发送（单册约 50 MB，远低于 200 MB 上限，自动转为 KFX 格式）。
  2. 打开书后点击顶部 **Aa → 字体 → 出版商字体**，即可呈现内嵌的思源宋体与霞鹜文楷。
  3. 轻点文中红色上标数字可弹出注释浮窗；轻点古图与老照片可全屏双指缩放细赏。
- **Apple Books / 微信读书 / Kobo / KOReader**：直接导入 `.epub` 即可原生识别出版商字体、多级卷目与弹窗注释。

---

## 🗺️ 后续选书路线图（Roadmap）

欢迎在 Issues 中投票或认领您最想读的下一部「古籍新读」精排作品：

- [x] **《五岳游草》（上、下册）** — 〔明〕王士性（明代人文地理与山水游记双绝，已完成）
- [ ] **《广志绎》** — 〔明〕王士性（与《五岳游草》并称双璧，明代中国人文地理奇书）
- [ ] **《洛阳伽蓝记》** — 〔北魏〕杨衒之（配北朝石刻造像拓片与早期洛阳旧影）
- [ ] **《东京梦华录》** — 〔宋〕孟元老（配《清明上河图》高清局部切片与宋代风物考）
- [ ] **《陶庵梦忆》** — 〔明〕张岱（配明末清初版画与江南早期黑白旧影）
- [ ] **《徐霞客游记》（精选精注本）** — 〔明〕徐弘祖（配清代舆图与西南早期探险摄影）

---

## 📂 仓库结构

```text
awesome-classical-books/
├── README.md                     # 项目主页与书库目录
├── docs/
│   └── TYPESETTING_SPEC.md       # 古籍新读 · 精排与编校规范
├── assets/previews/              # 封面展示与精排实景预览图
├── books/
│   └── wuyue-youcao/             # 首部书目：《五岳游草》（上、下册）
│       ├── README.md             # 书目简介、全九卷目录与统计
│       ├── CREDITS.md            # 371 幅公版舆图与早期摄影溯源表
│       ├── covers/               # 上下册封面预览
│       ├── data/                 # 全书 34 篇精译精注 JSON 数据
│       └── scripts/              # 轻量化 EPUB 3 构建与图文映射脚本
├── CONTRIBUTING.md               # 勘误、增图与新书共建指南
├── LICENSE                       # MIT（代码与脚本）
└── LICENSE-CONTENT               # CC BY-SA 4.0（译文、注释与版式）
```

---

## ⚖️ 开源协议

- **译文、注释与版式设计**：采用 [CC BY-SA 4.0](./LICENSE-CONTENT)（署名-相同方式共享 4.0 国际许可协议）。
- **构建脚本与样式代码**：采用 [MIT License](./LICENSE)。
- **内嵌字体**：思源宋体（Noto Serif SC）与霞鹜文楷（LXGW WenKai）均采用 **SIL OFL 1.1** 开源字体协议。
- **历史图版与早期旧影**：全部来自公有领域（Public Domain）馆藏档案，详见各书目 `CREDITS.md`。
