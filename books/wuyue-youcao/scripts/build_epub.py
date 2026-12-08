#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Build and validate 《五岳游草》现代全译精注本 (样章) EPUB 3 for Kindle."""

import html
import re
import shutil
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

from fontTools import subset

from sample_content import (
    BOOK_META,
    INTRO_CHAPTER,
    PREFACE_CHAPTER,
    SONGYOUJI_CHAPTER,
    VOL01_COVER,
)

ROOT = Path("/Users/manu/Code/AntiGProject/Kindle")
FONTS_SRC = ROOT / "fonts"
COVER_SRC = ROOT / "assets" / "cover.jpg"
FIGS_SRC = ROOT / "assets" / "songyouji_figs"
BUILD_DIR = ROOT / "build" / "sample_epub_v2_stage"
OUT_EPUB = ROOT / "五岳游草_精译精排图文样章_v2.epub"

FONT_FILES = [
    ("NotoSerifCJKsc-Regular.otf", "NotoSerifSC-Regular.otf", "font/otf"),
    ("NotoSerifCJKsc-SemiBold.otf", "NotoSerifSC-SemiBold.otf", "font/otf"),
    ("LXGWWenKai-Regular.ttf", "LXGWWenKai-Regular.ttf", "font/ttf"),
    ("LXGWWenKai-Medium.ttf", "LXGWWenKai-Medium.ttf", "font/ttf"),
]

# Subtle classical mountain-silhouette ornament SVG (crisp at any Kindle DPI)
MOUNTAIN_ORNAMENT_SVG = """<div class="ornament" aria-hidden="true">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 24" width="140" height="14">
  <line x1="8" y1="16" x2="78" y2="16" stroke="#8A8175" stroke-width="0.9"/>
  <path d="M84 18 L100 7 L110 14 L120 4 L131 14 L141 8 L156 18" fill="none" stroke="#3D3832" stroke-width="1.35" stroke-linejoin="round" stroke-linecap="round"/>
  <line x1="162" y1="16" x2="232" y2="16" stroke="#8A8175" stroke-width="0.9"/>
</svg>
</div>"""

END_ORNAMENT_SVG = """<div class="end-ornament" aria-hidden="true">
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 18" width="110" height="11">
  <line x1="10" y1="9" x2="72" y2="9" stroke="#B0A79A" stroke-width="0.8"/>
  <polygon points="90,3 96,9 90,15 84,9" fill="none" stroke="#8C2D23" stroke-width="1.1"/>
  <circle cx="90" cy="9" r="1.6" fill="#8C2D23"/>
  <line x1="108" y1="9" x2="170" y2="9" stroke="#B0A79A" stroke-width="0.8"/>
</svg>
</div>"""

MAIN_CSS = """@charset "UTF-8";

/* Embedded subsetted fonts */
@font-face {
  font-family: "NotoSerifSC";
  font-style: normal;
  font-weight: 400;
  src: url("../fonts/NotoSerifSC-Regular.otf") format("opentype");
}

@font-face {
  font-family: "NotoSerifSC";
  font-style: normal;
  font-weight: 600;
  src: url("../fonts/NotoSerifSC-SemiBold.otf") format("opentype");
}

@font-face {
  font-family: "LXGWWenKai";
  font-style: normal;
  font-weight: 400;
  src: url("../fonts/LXGWWenKai-Regular.ttf") format("truetype");
}

@font-face {
  font-family: "LXGWWenKai";
  font-style: normal;
  font-weight: 500;
  src: url("../fonts/LXGWWenKai-Medium.ttf") format("truetype");
}

/* Base typography optimized for Kindle KFX & e-ink */
html, body {
  margin: 0;
  padding: 0;
}

body {
  font-family: "NotoSerifSC", "Songti SC", "STSong", serif;
  font-weight: 400;
  font-size: 1em;
  line-height: 1.78;
  color: #1A1815;
  text-align: justify;
  padding: 0.4em 0.35em;
}

/* Cover page */
body.cover-page {
  margin: 0;
  padding: 0;
  text-align: center;
}

div.cover-wrap {
  text-align: center;
  margin: 0;
  padding: 0;
}

div.cover-wrap img {
  max-width: 100%;
  max-height: 98vh;
  height: auto;
  width: auto;
}

/* Title / colophon page */
div.title-page {
  margin: 2.2em auto 1.2em auto;
  padding: 2em 1.2em 1.6em 1.2em;
  border-top: 2px solid #2B2620;
  border-bottom: 2px solid #2B2620;
  text-align: center;
}

div.title-page-inner {
  border-top: 1px solid #B5ACA0;
  border-bottom: 1px solid #B5ACA0;
  padding: 2.2em 0.6em 1.8em 0.6em;
}

h1.book-title {
  font-family: "LXGWWenKai", "Kaiti SC", "STKaiti", serif;
  font-weight: 500;
  font-size: 2.15em;
  letter-spacing: 0.25em;
  color: #1A1815;
  margin: 0 0 0.45em 0;
  text-indent: 0;
  text-align: center;
}

p.book-subtitle {
  font-family: "LXGWWenKai", "Kaiti SC", serif;
  font-size: 1.02em;
  letter-spacing: 0.14em;
  color: #8C2D23;
  margin: 0 0 1.4em 0;
  text-indent: 0;
  text-align: center;
}

p.book-author {
  font-family: "NotoSerifSC", serif;
  font-size: 0.96em;
  letter-spacing: 0.12em;
  color: #3D3832;
  margin: 0.35em 0;
  text-indent: 0;
  text-align: center;
}

div.kindle-tip {
  margin: 2em 0.4em 0.6em 0.4em;
  padding: 0.9em 1.1em;
  background-color: #F6F4EF;
  border-left: 3px solid #8C2D23;
  text-align: left;
}

div.kindle-tip p.tip-title {
  font-family: "LXGWWenKai", serif;
  font-weight: 500;
  font-size: 0.92em;
  color: #8C2D23;
  margin: 0 0 0.35em 0;
  text-indent: 0;
}

div.kindle-tip p.tip-body {
  font-family: "NotoSerifSC", serif;
  font-size: 0.86em;
  line-height: 1.65;
  color: #3D3832;
  margin: 0;
  text-indent: 0;
}

/* Volume divider page (卷扉页) */
div.vol-divider {
  margin: 2.6em auto 1.2em auto;
  padding: 1.8em 1em;
  border-top: 1.5px solid #2B2620;
  border-bottom: 1.5px solid #2B2620;
  text-align: center;
}

p.vol-num {
  font-family: "LXGWWenKai", serif;
  font-size: 1.05em;
  letter-spacing: 0.3em;
  color: #8C2D23;
  margin: 0.4em 0 0.3em 0;
  text-indent: 0;
  text-align: center;
}

h1.vol-title {
  font-family: "LXGWWenKai", serif;
  font-weight: 500;
  font-size: 2.05em;
  letter-spacing: 0.28em;
  color: #1A1815;
  margin: 0.15em 0 0.65em 0;
  text-indent: 0;
  text-align: center;
}

p.vol-summary {
  font-family: "LXGWWenKai", serif;
  font-size: 0.95em;
  line-height: 1.75;
  color: #3D3832;
  margin: 1em 0.5em 1.2em 0.5em;
  text-indent: 2em;
  text-align: justify;
}

div.vol-toc-box {
  margin: 1.2em 0.5em 0.4em 0.5em;
  padding-top: 0.9em;
  border-top: 1px solid #D3CBC0;
  text-align: left;
}

p.vol-toc-heading {
  font-family: "LXGWWenKai", serif;
  font-size: 0.9em;
  letter-spacing: 0.16em;
  color: #6B6257;
  margin: 0 0 0.6em 0;
  text-indent: 0;
  text-align: center;
}

ul.vol-toc-list {
  list-style: none;
  margin: 0;
  padding: 0 0.4em;
}

ul.vol-toc-list li {
  font-size: 0.9em;
  line-height: 1.7;
  margin: 0.3em 0;
  color: #2B2620;
}

span.vol-toc-idx {
  font-family: "LXGWWenKai", serif;
  color: #8C2D23;
  margin-right: 0.45em;
}

span.vol-toc-note {
  font-size: 0.88em;
  color: #6E655A;
  margin-left: 0.4em;
}

/* Chapter header */
header.chapter-header {
  margin: 1.2em 0 1.4em 0;
  padding-bottom: 0.9em;
  border-bottom: 1px solid #C9C1B5;
  text-align: center;
}

p.chapter-kicker {
  font-family: "LXGWWenKai", serif;
  font-size: 0.88em;
  letter-spacing: 0.22em;
  color: #8C2D23;
  margin: 0 0 0.35em 0;
  text-indent: 0;
  text-align: center;
}

h1.chapter-title {
  font-family: "LXGWWenKai", "Kaiti SC", serif;
  font-weight: 500;
  font-size: 1.65em;
  letter-spacing: 0.14em;
  color: #1A1815;
  margin: 0.15em 0 0.45em 0;
  text-indent: 0;
  text-align: center;
}

div.ornament {
  text-align: center;
  margin: 0.35em 0 0.2em 0;
}

div.end-ornament {
  text-align: center;
  margin: 2em 0 1.2em 0;
}

/* Minimal chapter spatio-temporal metadata line (no spoiler summary) */
p.chapter-meta {
  font-family: "LXGWWenKai", "Kaiti SC", serif;
  font-size: 0.88em;
  letter-spacing: 0.12em;
  color: #6B6257;
  margin: 0.35em 0 0 0;
  text-indent: 0;
  text-align: center;
}

/* Archival maps & early B&W photographs */
figure.archival-fig {
  margin: 1.35em 0.15em 1.55em 0.15em;
  padding: 0;
  text-align: center;
  page-break-inside: avoid;
  break-inside: avoid;
}

div.archival-frame {
  display: inline-block;
  border: 1px solid #C8C0B4;
  padding: 4px;
  background-color: #FFFFFF;
  max-width: 98%;
}

img.archival-img {
  display: block;
  max-width: 100%;
  max-height: 76vh;
  width: auto;
  height: auto;
  margin: 0 auto;
}

figcaption.archival-cap {
  font-family: "LXGWWenKai", "Kaiti SC", serif;
  font-size: 0.82em;
  line-height: 1.58;
  color: #524B42;
  margin: 0.5em 0.5em 0 0.5em;
  text-align: center;
  text-indent: 0;
}

blockquote.epigraph {
  margin: 1em 0.6em 1.5em 0.6em;
  padding: 0.6em 1em;
  border-left: 2.5px solid #8A8175;
  font-family: "LXGWWenKai", serif;
  font-size: 0.94em;
  line-height: 1.7;
  color: #4A443C;
}

blockquote.epigraph p {
  margin: 0;
  text-indent: 0;
}

/* Section subheadings (in Intro) */
h2.section-title {
  font-family: "LXGWWenKai", serif;
  font-weight: 500;
  font-size: 1.18em;
  letter-spacing: 0.06em;
  color: #1A1815;
  margin: 1.6em 0 0.65em 0;
  padding-bottom: 0.25em;
  border-bottom: 1px solid #DDD6CB;
  text-indent: 0;
  page-break-after: avoid;
}

/* Body prose */
p.body-para {
  margin: 0 0 0.72em 0;
  text-indent: 2em;
  orphans: 2;
  widows: 2;
}

/* Zen verse / poetry inset */
blockquote.verse {
  margin: 1.15em 1.4em;
  padding: 0.7em 1.1em;
  border-top: 1px solid #D8D1C6;
  border-bottom: 1px solid #D8D1C6;
  background-color: #FAF9F6;
  text-align: center;
}

blockquote.verse p {
  font-family: "LXGWWenKai", serif;
  font-weight: 500;
  font-size: 1.02em;
  letter-spacing: 0.08em;
  line-height: 1.85;
  color: #24201B;
  margin: 0;
  text-indent: 0;
  text-align: center;
}

/* Colophon signature line */
p.signature {
  font-family: "LXGWWenKai", serif;
  font-size: 0.94em;
  color: #4A443C;
  margin: 1.4em 0 0.8em 0;
  text-indent: 0;
  text-align: right;
}

/* Geographical overview table */
table.geo-table {
  width: 100%;
  border-collapse: collapse;
  margin: 1em 0 1.4em 0;
  font-size: 0.84em;
  line-height: 1.55;
}

table.geo-table th {
  font-family: "NotoSerifSC", serif;
  font-weight: 600;
  color: #1A1815;
  background-color: #F2EFE9;
  border-top: 1.5px solid #3D3832;
  border-bottom: 1px solid #7A7267;
  padding: 0.5em 0.4em;
  text-align: left;
}

table.geo-table td {
  border-bottom: 1px solid #DED8CE;
  padding: 0.48em 0.4em;
  vertical-align: top;
  color: #26221D;
}

/* Kindle native popup footnote references */
a.noteref {
  font-family: "NotoSerifSC", serif;
  font-size: 0.72em;
  line-height: 0;
  vertical-align: super;
  color: #8C2D23;
  text-decoration: none;
  padding: 0 0.14em;
  font-weight: 600;
}

/* Footnotes section at chapter end */
section.footnotes {
  margin-top: 2.2em;
  padding-top: 1em;
  border-top: 1px solid #C9C1B5;
}

h2.footnotes-heading {
  font-family: "LXGWWenKai", serif;
  font-weight: 500;
  font-size: 1.02em;
  letter-spacing: 0.15em;
  color: #5C5449;
  margin: 0 0 0.8em 0;
  text-indent: 0;
}

aside.footnote {
  margin: 0 0 0.55em 0;
}

aside.footnote p {
  font-family: "NotoSerifSC", serif;
  font-size: 0.84em;
  line-height: 1.65;
  color: #423D36;
  margin: 0;
  text-indent: 0;
  text-align: justify;
}

a.fn-back {
  color: #8C2D23;
  text-decoration: none;
  font-weight: 600;
  margin-right: 0.25em;
}

/* Navigation / TOC page */
nav#toc h1 {
  font-family: "LXGWWenKai", serif;
  font-weight: 500;
  font-size: 1.55em;
  letter-spacing: 0.25em;
  color: #1A1815;
  text-align: center;
  margin: 1em 0 0.8em 0;
  padding-bottom: 0.5em;
  border-bottom: 1px solid #C9C1B5;
}

nav#toc ol {
  list-style: none;
  padding: 0 0.4em;
  margin: 0.6em 0;
}

nav#toc li {
  margin: 0.55em 0;
  line-height: 1.65;
}

nav#toc li.toc-sub {
  padding-left: 1.4em;
  margin: 0.35em 0;
}

nav#toc a {
  color: #1A1815;
  text-decoration: none;
  font-family: "NotoSerifSC", serif;
}
"""


def xhtml_doc(title: str, body_html: str, body_class: str = "") -> str:
    cls_attr = f' class="{body_class}"' if body_class else ""
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="zh-CN" lang="zh-CN">
<head>
  <meta charset="UTF-8"/>
  <title>{html.escape(title)}</title>
  <link rel="stylesheet" type="text/css" href="../styles/main.css"/>
</head>
<body{cls_attr}>
{body_html}
</body>
</html>
"""


def render_paragraph_with_footnotes(text: str, fn_index_map: dict) -> str:
    """Replace `[fn:ID]` markers with Kindle-compatible EPUB 3 noteref links."""
    escaped = html.escape(text)

    def repl(match):
        fn_id = match.group(1)
        if fn_id not in fn_index_map:
            raise ValueError(f"Unknown footnote id: {fn_id}")
        num = fn_index_map[fn_id]
        return (
            f'<a class="noteref" epub:type="noteref" '
            f'href="#fn-{fn_id}" id="fnref-{fn_id}">[{num}]</a>'
        )

    return re.sub(r"\[fn:([a-zA-Z0-9_-]+)\]", repl, escaped)


def render_footnotes_section(footnotes: list, fn_index_map: dict) -> str:
    if not footnotes:
        return ""
    items = []
    for fn in footnotes:
        fn_id = fn["id"]
        num = fn_index_map[fn_id]
        txt = html.escape(fn["text"])
        items.append(
            f'  <aside class="footnote" epub:type="footnote" id="fn-{fn_id}">\n'
            f'    <p><a class="fn-back" href="#fnref-{fn_id}">〔{num}〕</a>{txt}</p>\n'
            f"  </aside>"
        )
    return (
        '<section class="footnotes" epub:type="footnotes">\n'
        '  <h2 class="footnotes-heading">本篇注释</h2>\n'
        + "\n".join(items)
        + "\n</section>"
    )


def build_cover_xhtml() -> str:
    body = """<div class="cover-wrap">
  <img src="../images/cover.jpg" alt="五岳游草 封面"/>
</div>"""
    return xhtml_doc("封面", body, body_class="cover-page")


def build_titlepage_xhtml() -> str:
    body = f"""<div class="title-page">
  <div class="title-page-inner">
    <h1 class="book-title">{html.escape(BOOK_META['full_title'])}</h1>
    <p class="book-subtitle">{html.escape(BOOK_META['subtitle'])}</p>
    {MOUNTAIN_ORNAMENT_SVG}
    <p class="book-author">{html.escape(BOOK_META['author'])} 著</p>
    <p class="book-author">现代全译精注 · 思源宋体 / 霞鹜文楷精排</p>
  </div>
</div>
<div class="kindle-tip">
  <p class="tip-title">Kindle 阅读提示</p>
  <p class="tip-body">本电子书已针对 Send to Kindle（KFX）与墨水屏灰度专门调优。阅读时请点击页面上方菜单「Aa → 字体」，选择<strong>「出版商字体」</strong>，即可完整呈现内嵌的思源宋体正文与霞鹜文楷标题；轻点正文中的上标数字（如 [1]），即可直接弹窗查看明代古今地名、典故与风物注释。</p>
</div>"""
    return xhtml_doc("扉页", body)


def build_intro_xhtml() -> str:
    parts = [
        '<header class="chapter-header">',
        f'  <p class="chapter-kicker">{html.escape(INTRO_CHAPTER["kicker"])}</p>',
        f'  <h1 class="chapter-title">{html.escape(INTRO_CHAPTER["title"])}</h1>',
        f"  {MOUNTAIN_ORNAMENT_SVG}",
        "</header>",
        '<blockquote class="epigraph">',
        f'  <p>{html.escape(INTRO_CHAPTER["epigraph"])}</p>',
        "</blockquote>",
    ]
    for sec in INTRO_CHAPTER["sections"]:
        parts.append(f'<h2 class="section-title">{html.escape(sec["heading"])}</h2>')
        for p in sec["paragraphs"]:
            parts.append(f'<p class="body-para">{html.escape(p)}</p>')
        if "table" in sec:
            tbl = sec["table"]
            parts.append('<table class="geo-table">')
            parts.append("  <thead><tr>")
            for h in tbl["headers"]:
                parts.append(f"    <th>{html.escape(h)}</th>")
            parts.append("  </tr></thead>")
            parts.append("  <tbody>")
            for row in tbl["rows"]:
                parts.append("    <tr>")
                for cell in row:
                    parts.append(f"      <td>{html.escape(cell)}</td>")
                parts.append("    </tr>")
            parts.append("  </tbody>")
            parts.append("</table>")
    parts.append(END_ORNAMENT_SVG)
    return xhtml_doc(INTRO_CHAPTER["title"], "\n".join(parts))


def build_prose_chapter_xhtml(chapter: dict) -> str:
    fn_index_map = {fn["id"]: i + 1 for i, fn in enumerate(chapter["footnotes"])}
    figures_map = chapter.get("figures", {})
    parts = [
        '<header class="chapter-header">',
        f'  <p class="chapter-kicker">{html.escape(chapter["kicker"])}</p>',
        f'  <h1 class="chapter-title">{html.escape(chapter["title"])}</h1>',
        f"  {MOUNTAIN_ORNAMENT_SVG}",
    ]
    if chapter.get("meta_line"):
        parts.append(f'  <p class="chapter-meta">{html.escape(chapter["meta_line"])}</p>')
    parts.append("</header>")

    for idx, p in enumerate(chapter["paragraphs"]):
        # Special styling for standalone Zen verse or final colophon line
        if p.startswith("“活人做死事"):
            parts.append(
                f'<blockquote class="verse"><p>{render_paragraph_with_footnotes(p, fn_index_map)}</p></blockquote>'
            )
        elif chapter["id"] == "preface" and idx == len(chapter["paragraphs"]) - 1:
            parts.append(
                f'<p class="signature">{render_paragraph_with_footnotes(p, fn_index_map)}</p>'
            )
        else:
            parts.append(
                f'<p class="body-para">{render_paragraph_with_footnotes(p, fn_index_map)}</p>'
            )
        # Render any archival figures attached right after this paragraph
        if idx in figures_map:
            for fname, caption in figures_map[idx]:
                parts.append(
                    '<figure class="archival-fig">\n'
                    '  <div class="archival-frame">\n'
                    f'    <img class="archival-img" src="../images/{html.escape(fname)}" alt="{html.escape(caption)}"/>\n'
                    '  </div>\n'
                    f'  <figcaption class="archival-cap">{html.escape(caption)}</figcaption>\n'
                    '</figure>'
                )
    parts.append(END_ORNAMENT_SVG)
    parts.append(render_footnotes_section(chapter["footnotes"], fn_index_map))
    return xhtml_doc(chapter["title"], "\n".join(parts))


def build_vol01_cover_xhtml() -> str:
    items = []
    for idx_str, name, note in VOL01_COVER["chapters_preview"]:
        items.append(
            f'    <li><span class="vol-toc-idx">{html.escape(idx_str)}、</span>'
            f'<strong>{html.escape(name)}</strong>'
            f'<span class="vol-toc-note">——{html.escape(note)}</span></li>'
        )
    body = f"""<div class="vol-divider">
  <p class="vol-num">{html.escape(VOL01_COVER['volume_num'])}</p>
  <h1 class="vol-title">{html.escape(VOL01_COVER['volume_title'])}</h1>
  {MOUNTAIN_ORNAMENT_SVG}
  <p class="vol-summary">{html.escape(VOL01_COVER['summary'])}</p>
  <div class="vol-toc-box">
    <p class="vol-toc-heading">本卷篇目</p>
    <ul class="vol-toc-list">
{chr(10).join(items)}
    </ul>
  </div>
</div>"""
    return xhtml_doc(VOL01_COVER["toc_title"], body)


def build_nav_xhtml() -> str:
    body = """<nav epub:type="toc" id="toc">
  <h1>目录</h1>
  <ol>
    <li><a href="text/titlepage.xhtml">扉页与阅读提示</a></li>
    <li><a href="text/intro.xhtml">导读：以足丈量山河的人文行者</a></li>
    <li><a href="text/preface.xhtml">五岳游草自序</a></li>
    <li><a href="text/vol01_cover.xhtml">卷一 · 岳游</a>
      <ol>
        <li class="toc-sub"><a href="text/vol01_01_songyouji.xhtml">嵩游记（中岳嵩山）</a></li>
      </ol>
    </li>
  </ol>
</nav>
<nav epub:type="landmarks" id="landmarks" hidden="">
  <h2>导航地标</h2>
  <ol>
    <li><a epub:type="cover" href="text/cover.xhtml">封面</a></li>
    <li><a epub:type="toc" href="nav.xhtml">目录</a></li>
    <li><a epub:type="bodymatter" href="text/preface.xhtml">正文开始</a></li>
  </ol>
</nav>"""
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="zh-CN" lang="zh-CN">
<head>
  <meta charset="UTF-8"/>
  <title>目录</title>
  <link rel="stylesheet" type="text/css" href="styles/main.css"/>
</head>
<body>
{body}
</body>
</html>
"""


def build_toc_ncx() -> str:
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1">
  <head>
    <meta name="dtb:uid" content="{BOOK_META['identifier']}"/>
    <meta name="dtb:depth" content="2"/>
    <meta name="dtb:totalPageCount" content="0"/>
    <meta name="dtb:maxPageNumber" content="0"/>
  </head>
  <docTitle><text>{html.escape(BOOK_META['title'])}</text></docTitle>
  <navMap>
    <navPoint id="np-1" playOrder="1">
      <navLabel><text>扉页与阅读提示</text></navLabel>
      <content src="text/titlepage.xhtml"/>
    </navPoint>
    <navPoint id="np-2" playOrder="2">
      <navLabel><text>导读：以足丈量山河的人文行者</text></navLabel>
      <content src="text/intro.xhtml"/>
    </navPoint>
    <navPoint id="np-3" playOrder="3">
      <navLabel><text>五岳游草自序</text></navLabel>
      <content src="text/preface.xhtml"/>
    </navPoint>
    <navPoint id="np-4" playOrder="4">
      <navLabel><text>卷一 · 岳游</text></navLabel>
      <content src="text/vol01_cover.xhtml"/>
      <navPoint id="np-5" playOrder="5">
        <navLabel><text>嵩游记（中岳嵩山）</text></navLabel>
        <content src="text/vol01_01_songyouji.xhtml"/>
      </navPoint>
    </navPoint>
  </navMap>
</ncx>
"""


def build_content_opf(fig_files: list) -> str:
    modified = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    font_items = []
    for idx, (_, dst_name, mime) in enumerate(FONT_FILES, start=1):
        font_items.append(
            f'    <item id="font-{idx}" href="fonts/{dst_name}" media-type="{mime}"/>'
        )
    img_items = []
    for idx, fname in enumerate(fig_files, start=1):
        img_items.append(
            f'    <item id="img-{idx:02d}" href="images/{fname}" media-type="image/jpeg"/>'
        )
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="zh-CN">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">{BOOK_META['identifier']}</dc:identifier>
    <dc:title>{html.escape(BOOK_META['title'])}</dc:title>
    <dc:creator>{html.escape(BOOK_META['author'])}</dc:creator>
    <dc:language>{BOOK_META['language']}</dc:language>
    <dc:description>{html.escape(BOOK_META['description'])}</dc:description>
    <dc:publisher>五岳游草精译精排工作室</dc:publisher>
    <dc:date>{BOOK_META['date']}</dc:date>
    <meta property="dcterms:modified">{modified}</meta>
    <meta name="cover" content="cover-image"/>
  </metadata>
  <manifest>
    <item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>
    <item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>
    <item id="css" href="styles/main.css" media-type="text/css"/>
    <item id="cover-image" href="images/cover.jpg" media-type="image/jpeg" properties="cover-image"/>
{chr(10).join(img_items)}
{chr(10).join(font_items)}
    <item id="cover" href="text/cover.xhtml" media-type="application/xhtml+xml"/>
    <item id="titlepage" href="text/titlepage.xhtml" media-type="application/xhtml+xml"/>
    <item id="intro" href="text/intro.xhtml" media-type="application/xhtml+xml"/>
    <item id="preface" href="text/preface.xhtml" media-type="application/xhtml+xml"/>
    <item id="vol01_cover" href="text/vol01_cover.xhtml" media-type="application/xhtml+xml"/>
    <item id="vol01_01_songyouji" href="text/vol01_01_songyouji.xhtml" media-type="application/xhtml+xml"/>
  </manifest>
  <spine toc="ncx">
    <itemref idref="cover" linear="yes"/>
    <itemref idref="titlepage"/>
    <itemref idref="intro"/>
    <itemref idref="preface"/>
    <itemref idref="vol01_cover"/>
    <itemref idref="vol01_01_songyouji"/>
  </spine>
  <guide>
    <reference type="cover" title="封面" href="text/cover.xhtml"/>
    <reference type="toc" title="目录" href="nav.xhtml"/>
    <reference type="text" title="正文" href="text/preface.xhtml"/>
  </guide>
</package>
"""


def collect_used_chars(oebps_dir: Path) -> str:
    chars = set(
        "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
        " .,;:!?()[]{}<>/-_+='\"·—…《》「」『』【】〔〕，。、；：？！“”‘’（）"
    )
    for xhtml in oebps_dir.rglob("*.xhtml"):
        raw = xhtml.read_text(encoding="utf-8")
        # Strip tags
        text = html.unescape(re.sub(r"<[^>]+>", "", raw))
        chars.update(text)
    return "".join(sorted(chars))


def subset_fonts(used_chars: str, out_fonts_dir: Path):
    out_fonts_dir.mkdir(parents=True, exist_ok=True)
    for src_name, dst_name, _ in FONT_FILES:
        src_path = FONTS_SRC / src_name
        dst_path = out_fonts_dir / dst_name
        options = subset.Options()
        options.layout_features = ["*"]
        options.name_IDs = ["*"]
        options.glyph_names = False
        options.symbol_cmap = True
        options.legacy_cmap = True
        options.notdef_outline = True
        font = subset.load_font(str(src_path), options)
        subsetter = subset.Subsetter(options=options)
        subsetter.populate(text=used_chars)
        subsetter.subset(font)
        subset.save_font(font, str(dst_path), options)
        font.close()
        orig_kb = src_path.stat().st_size // 1024
        sub_kb = dst_path.stat().st_size // 1024
        print(f"Subset {dst_name}: {orig_kb} KB -> {sub_kb} KB ({len(used_chars)} unique chars)")


def validate_stage(stage_dir: Path):
    """Validate XML well-formedness and internal links/footnote anchors."""
    xml_files = (
        list(stage_dir.rglob("*.xhtml"))
        + list(stage_dir.rglob("*.opf"))
        + list(stage_dir.rglob("*.ncx"))
        + list(stage_dir.rglob("*.xml"))
    )
    for xf in xml_files:
        ET.parse(xf)
    print(f"XML well-formedness OK across {len(xml_files)} files.")

    # Verify all footnote references match footnote targets
    for xh in (stage_dir / "OEBPS" / "text").glob("*.xhtml"):
        txt = xh.read_text(encoding="utf-8")
        refs = set(re.findall(r'href="#(fn-[^"]+)"', txt))
        targets = set(re.findall(r'id="(fn-[^"]+)"', txt))
        if refs != targets:
            raise AssertionError(f"Footnote mismatch in {xh.name}: refs={refs}, targets={targets}")
    print("Footnote anchor integrity OK.")


def package_epub(stage_dir: Path, out_epub: Path):
    if out_epub.exists():
        out_epub.unlink()
    with zipfile.ZipFile(out_epub, "w") as zf:
        # 1. mimetype MUST be first and uncompressed
        zf.write(stage_dir / "mimetype", "mimetype", compress_type=zipfile.ZIP_STORED)
        # 2. All other files compressed
        for path in sorted(stage_dir.rglob("*")):
            if path.is_dir() or path.name == "mimetype":
                continue
            rel = path.relative_to(stage_dir).as_posix()
            zf.write(path, rel, compress_type=zipfile.ZIP_DEFLATED)
    print(f"Packaged EPUB: {out_epub} ({out_epub.stat().st_size / (1024 * 1024):.2f} MB)")


def main():
    if BUILD_DIR.exists():
        shutil.rmtree(BUILD_DIR)
    meta_inf = BUILD_DIR / "META-INF"
    oebps = BUILD_DIR / "OEBPS"
    text_dir = oebps / "text"
    styles_dir = oebps / "styles"
    images_dir = oebps / "images"
    fonts_dir = oebps / "fonts"

    for d in (meta_inf, text_dir, styles_dir, images_dir, fonts_dir):
        d.mkdir(parents=True, exist_ok=True)

    # mimetype
    (BUILD_DIR / "mimetype").write_text("application/epub+zip", encoding="ascii")

    # META-INF/container.xml
    (meta_inf / "container.xml").write_text(
        """<?xml version="1.0" encoding="UTF-8"?>
<container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">
  <rootfiles>
    <rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/>
  </rootfiles>
</container>
""",
        encoding="utf-8",
    )

    # Styles, cover image & archival figures
    (styles_dir / "main.css").write_text(MAIN_CSS, encoding="utf-8")
    shutil.copy2(COVER_SRC, images_dir / "cover.jpg")
    fig_files = []
    for img_path in sorted(FIGS_SRC.glob("*.jpg")):
        shutil.copy2(img_path, images_dir / img_path.name)
        fig_files.append(img_path.name)

    # XHTML documents
    (text_dir / "cover.xhtml").write_text(build_cover_xhtml(), encoding="utf-8")
    (text_dir / "titlepage.xhtml").write_text(build_titlepage_xhtml(), encoding="utf-8")
    (text_dir / "intro.xhtml").write_text(build_intro_xhtml(), encoding="utf-8")
    (text_dir / "preface.xhtml").write_text(build_prose_chapter_xhtml(PREFACE_CHAPTER), encoding="utf-8")
    (text_dir / "vol01_cover.xhtml").write_text(build_vol01_cover_xhtml(), encoding="utf-8")
    (text_dir / "vol01_01_songyouji.xhtml").write_text(
        build_prose_chapter_xhtml(SONGYOUJI_CHAPTER), encoding="utf-8"
    )

    # Navigation & OPF
    (oebps / "nav.xhtml").write_text(build_nav_xhtml(), encoding="utf-8")
    (oebps / "toc.ncx").write_text(build_toc_ncx(), encoding="utf-8")
    (oebps / "content.opf").write_text(build_content_opf(fig_files), encoding="utf-8")

    # Subset fonts to exact characters used
    used_chars = collect_used_chars(oebps)
    subset_fonts(used_chars, fonts_dir)

    # Validate & zip
    validate_stage(BUILD_DIR)
    package_epub(BUILD_DIR, OUT_EPUB)


if __name__ == "__main__":
    main()
