#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build and validate 《五岳游草（上册）》 (自序 + 卷一至卷四) EPUB 3 for Kindle (KFX).
"""

import html
import json
import re
import shutil
import zipfile
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path

from fontTools import subset

from sample_content import INTRO_CHAPTER, PREFACE_CHAPTER, SONGYOUJI_CHAPTER
from upper_figures import UPPER_FIGURES
from build_epub import (
    FONT_FILES,
    MAIN_CSS,
    MOUNTAIN_ORNAMENT_SVG,
    END_ORNAMENT_SVG,
    xhtml_doc,
)

ROOT = Path("/Users/manu/Code/AntiGProject/Kindle")
FONTS_SRC = ROOT / "fonts"
COVER_SRC = ROOT / "assets" / "cover_upper.jpg"
FIGS_SRC = ROOT / "assets" / "upper_figs"
BOOK_DATA_DIR = ROOT / "src" / "book_data"
BUILD_DIR = ROOT / "build" / "upper_epub_stage"
OUT_EPUB = ROOT / "五岳游草（上册）.epub"

BOOK_META = {
    "title": "五岳游草（上册）",
    "full_title": "五岳游草 · 上册",
    "subtitle": "现代全译精注 · 古刻舆图与早期影像珍藏本",
    "author": "〔明〕王士性",
    "translator": "Antigravity 精译精注",
    "language": "zh-CN",
    "identifier": "urn:uuid:5df1aecd-2375-470b-ae53-d41b589f39ad",
    "date": "2026-12-06",
    "description": "明代人文地理学家、散文家王士性《五岳游草》现代白话全译精注本上册，收录导读、王士性自序及卷一《岳游》、卷二《大河南北诸游》、卷三《吴游》、卷四《越游上》共十八篇山水游记，随文精配清康熙原刊本山川版画舆图与1907—1920年代黑白摄影珍稀旧影。",
}

VOLUMES = [
    {
        "id": "vol01_cover",
        "num": "卷 一",
        "title": "岳 游",
        "toc_title": "卷一 · 岳游",
        "summary": "收录王士性历游中岳嵩山、东岳泰山、西岳华山、南岳衡山与北岳恒山五篇名记，勾勒华夏五岳磅礴气象。",
        "chapters": [
            ("vol01_01_songyouji", "嵩游记", "中岳嵩山 · 河南登封", None),
            ("vol01_02_daiyouji", "岱游记", "东岳泰山 · 山东泰安", "vol01_02_daiyouji.json"),
            ("vol01_03_huayouji", "华游记", "西岳华山 · 陕西华阴", "vol01_03_huayouji.json"),
            ("vol01_04_hengyouji", "衡游记", "南岳衡山 · 湖南衡山", "vol01_04_hengyouji.json"),
            ("vol01_05_hengyouji_n", "恒游记", "北岳恒山 · 山西浑源", "vol01_05_hengyouji_n.json"),
        ],
    },
    {
        "id": "vol02_cover",
        "num": "卷 二",
        "title": "大河南北诸游",
        "toc_title": "卷二 · 大河南北诸游",
        "summary": "收录王士性奔走燕赵、伊洛、关中、京郊西山、曲阜阙里、大梁开封与运河茶城之纪行五篇，尽览北方山川古迹与历史兴衰。",
        "chapters": [
            ("vol02_01_xizhengli", "西征历", "京师至陕甘 · 燕赵关中", "vol02_01_xizhengli.json"),
            ("vol02_02_xishanyouji", "西山游记", "北京西郊 · 玉泉香山碧云", "vol02_02_xishanyouji.json"),
            ("vol02_03_yequeliji", "谒阙里记", "山东曲阜 · 孔庙孔林", "vol02_03_yequeliji.json"),
            ("vol02_04_youliangji", "游梁记", "中州河南 · 南阳至开封", "vol02_04_youliangji.json"),
            ("vol02_05_chacheng", "游茶城白云洞记", "江苏徐州 · 运河茶城", "vol02_05_chacheng.json"),
        ],
    },
    {
        "id": "vol03_cover",
        "num": "卷 三",
        "title": "吴 游",
        "toc_title": "卷三 · 吴游",
        "summary": "收录王士性漫游嘉兴、姑苏、无锡、京口三山、金陵留都、武林西湖与徽州白岳齐云之名篇四题，尽显东南山水人文之盛。",
        "chapters": [
            ("vol03_01_wuyoujixing", "吴游纪行", "嘉兴·苏州·镇江·九华", "vol03_01_wuyoujixing.json"),
            ("vol03_02_liudushuyou", "留都述游", "明代南京 · 钟山牛首燕子矶", "vol03_02_liudushuyou.json"),
            ("vol03_03_wulin", "游武林湖山六记", "浙江杭州 · 西湖六记与吴山", "vol03_03_wulin.json"),
            ("vol03_04_baiyue", "白岳游记", "安徽休宁 · 白岳齐云山", "vol03_04_baiyue.json"),
        ],
    },
    {
        "id": "vol04_cover",
        "num": "卷 四",
        "title": "越 游 上",
        "toc_title": "卷四 · 越游上",
        "summary": "收录王士性遍访桑梓浙东两越之胜景，自新昌南明、雪窦四明、会稽禹穴兰亭、金华三洞、仙都至天台、雁荡与故乡台州，情韵深醇。",
        "chapters": [
            ("vol04_01_yueyouji", "越游记", "浙东两越 · 会稽雪窦金华仙都", "vol04_01_yueyouji.json"),
            ("vol04_02_tiantai", "入天台山志", "浙江天台 · 国清华顶石梁", "vol04_02_tiantai.json"),
            ("vol04_03_yandang", "游雁宕记", "浙江温州 · 灵峰灵岩大龙湫", "vol04_03_yandang.json"),
            ("vol04_04_taizhong", "台中山水可游者记", "浙江台州 · 临海故乡山水", "vol04_04_taizhong.json"),
        ],
    },
]


def render_archival_figure(filename: str, caption: str) -> str:
    cap_esc = html.escape(caption)
    alt_esc = html.escape(caption.split("（")[0])
    return (
        f'<figure class="archival-fig">\n'
        f'  <div class="archival-frame">'
        f'<img class="archival-img" src="../images/{filename}" alt="{alt_esc}"/>'
        f'</div>\n'
        f'  <figcaption class="archival-cap">{cap_esc}</figcaption>\n'
        f'</figure>'
    )


def render_inline_text(text: str, fn_index_map: dict, used_fns: set) -> str:
    """Escape HTML and replace [fn:ID] with Kindle native popup noteref links."""
    parts = re.split(r"(\[fn:[A-Za-z0-9_]+\])", text)
    out = []
    for part in parts:
        m = re.fullmatch(r"\[fn:([A-Za-z0-9_]+)\]", part)
        if m:
            fid = m.group(1)
            if fid not in fn_index_map:
                raise KeyError(f"Unknown footnote id in text: {fid}")
            num = fn_index_map[fid]
            used_fns.add(fid)
            out.append(
                f'<a class="noteref" epub:type="noteref" href="#fn-{fid}" id="fnref-{fid}">[{num}]</a>'
            )
        else:
            out.append(html.escape(part))
    return "".join(out)


def build_cover_xhtml() -> str:
    body = (
        '<div class="cover-wrap">'
        '<img src="../images/cover_upper.jpg" alt="五岳游草（上册）封面"/>'
        "</div>"
    )
    return xhtml_doc("封面", body, body_class="cover-page")


def build_titlepage_xhtml() -> str:
    body = f"""<div class="title-page">
  <div class="title-page-inner">
    <h1 class="book-title">{html.escape(BOOK_META['full_title'])}</h1>
    <p class="book-subtitle">{html.escape(BOOK_META['subtitle'])}</p>
    {MOUNTAIN_ORNAMENT_SVG}
    <p class="book-author">{html.escape(BOOK_META['author'])} 著</p>
    <p class="book-author">{html.escape(BOOK_META['translator'])}</p>
    <p class="book-author" style="font-size:0.86em; color:#6B6257; margin-top:0.8em;">收录：导读 · 自序 · 卷一至卷四（共十八篇）</p>
  </div>
</div>
<div class="kindle-tip">
  <p class="tip-title">Kindle 悦读提示</p>
  <p class="tip-body">本书已内嵌思源宋体（正文）与霞鹜文楷（标题、图注与卷扉页）。在 Kindle 上打开后，请点击页面顶部 <strong>Aa → 字体 → 出版商字体</strong>，以获得最佳古雅排版观感。文中红色上标数字支持 Kindle 原生弹窗注释，轻点即可查阅；书中插图皆为清康熙原刊本木刻舆图与晚清民国早期实拍黑白旧影，轻点图片可全屏缩放细赏。</p>
</div>"""
    return xhtml_doc(BOOK_META["title"], body)


def build_intro_xhtml() -> str:
    # Customize intro slightly to mention 上册 / 下册 cleanly
    ch = INTRO_CHAPTER
    parts = [
        '<header class="chapter-header">',
        f'  <p class="chapter-kicker">{html.escape(ch["kicker"])}</p>',
        f'  <h1 class="chapter-title">{html.escape(ch["title"])}</h1>',
        f"  {MOUNTAIN_ORNAMENT_SVG}",
        "</header>",
        f'<blockquote class="epigraph"><p>{html.escape(ch["epigraph"])}</p></blockquote>',
    ]
    for sec in ch["sections"]:
        parts.append(f'<h2 class="section-title">{html.escape(sec["heading"])}</h2>')
        for p in sec["paragraphs"]:
            # Update minor wording for Upper/Lower two-volume edition
            p_adj = p.replace(
                "本全译精注本专为现代纯白话深度阅读而作，收录王士性自序、卷一至卷七游记及卷十一至卷十二《广游志》全部散文篇章",
                "本全译精注本专为现代纯白话深度阅读而作，分上、下两册出版：上册收录自序及卷一至卷四（五岳、中原与吴越）；下册收录卷五至卷七及卷十一至十二《广游志》（浙东深山、巴蜀三峡、荆楚滇粤与南北杂志）",
            )
            p_adj = p_adj.replace(
                "以明清通行本及《钦定古今图书集成》《文章辨体汇选》等公开古籍善本互校",
                "以中国国家图书馆藏清康熙刻本《五岳游草》为主要底本，参校明刻本及《古今图书集成》等善本",
            )
            parts.append(f'<p class="body-para">{html.escape(p_adj)}</p>')
        if "table" in sec:
            tbl = sec["table"]
            parts.append('<table class="geo-table">')
            parts.append("<thead><tr>")
            for h in tbl["headers"]:
                parts.append(f"<th>{html.escape(h)}</th>")
            parts.append("</tr></thead><tbody>")
            for row in tbl["rows"]:
                parts.append("<tr>")
                for cell in row:
                    parts.append(f"<td>{html.escape(cell)}</td>")
                parts.append("</tr>")
            parts.append("</tbody></table>")
    parts.append(END_ORNAMENT_SVG)
    return xhtml_doc(ch["title"], "\n".join(parts))


def build_volume_cover_xhtml(vol: dict) -> str:
    cn_nums = ["一", "二", "三", "四", "五", "六", "七", "八"]
    items = []
    for idx, (cid, title, note, _) in enumerate(vol["chapters"]):
        items.append(
            f'<li><span class="vol-toc-idx">{cn_nums[idx]}、</span>'
            f'<a href="{cid}.xhtml" style="color:#1A1815;text-decoration:none;">{html.escape(title)}</a>'
            f'<span class="vol-toc-note">（{html.escape(note)}）</span></li>'
        )
    body = f"""<div class="vol-divider">
  <p class="vol-num">{html.escape(vol['num'])}</p>
  <h1 class="vol-title">{html.escape(vol['title'])}</h1>
  {MOUNTAIN_ORNAMENT_SVG}
  <p class="vol-summary">{html.escape(vol['summary'])}</p>
  <div class="vol-toc-box">
    <p class="vol-toc-heading">本卷篇目</p>
    <ul class="vol-toc-list">
      {''.join(items)}
    </ul>
  </div>
</div>"""
    return xhtml_doc(vol["toc_title"], body)


def build_chapter_xhtml(ch: dict, chapter_id: str, extra_figures: dict = None) -> tuple:
    """Return (xhtml_str, used_images_list, fn_count)."""
    footnotes = ch.get("footnotes", [])
    fn_index_map = {}
    fn_list = []
    # Support both dict-style (JSON) and tuple-style (sample_content.py) footnotes
    for idx, fn in enumerate(footnotes, start=1):
        if isinstance(fn, dict):
            fid = fn["id"]
            term = fn.get("term", "")
            text = fn["text"]
            full_text = f"{term}：{text}" if term and not text.startswith(term) else text
        else:
            fid, full_text = fn
        fn_index_map[fid] = idx
        fn_list.append((fid, idx, full_text))

    used_fns = set()
    used_imgs = []
    figures_map = {}
    if ch.get("figures"):
        figures_map.update(ch["figures"])
    if extra_figures:
        figures_map.update(extra_figures)

    parts = [
        '<header class="chapter-header">',
        f'  <p class="chapter-kicker">{html.escape(ch.get("kicker", ""))}</p>',
        f'  <h1 class="chapter-title">{html.escape(ch["title"])}</h1>',
        f"  {MOUNTAIN_ORNAMENT_SVG}",
    ]
    if ch.get("meta_line"):
        parts.append(f'  <p class="chapter-meta">{html.escape(ch["meta_line"])}</p>')
    parts.append("</header>")

    for p_idx, item in enumerate(ch["paragraphs"]):
        if isinstance(item, dict) and item.get("type") == "verse":
            lines_html = "<br/>".join(
                render_inline_text(line, fn_index_map, used_fns) for line in item["lines"]
            )
            parts.append(f'<blockquote class="verse"><p>{lines_html}</p></blockquote>')
        elif isinstance(item, str) and item.strip().startswith("### "):
            sub = item.strip()[4:].strip()
            parts.append(f'<h2 class="section-title">{html.escape(sub)}</h2>')
        else:
            rendered = render_inline_text(item, fn_index_map, used_fns)
            parts.append(f'<p class="body-para">{rendered}</p>')

        # Insert any archival figures anchored to this paragraph
        if p_idx in figures_map:
            for fig_file, fig_cap in figures_map[p_idx]:
                # Assert no figure numbering prefix like 图一：
                if re.match(r"^图[一二三四五六七八九十百0-9]+[：:]", fig_cap):
                    raise ValueError(f"Figure caption still has number prefix: {fig_cap}")
                parts.append(render_archival_figure(fig_file, fig_cap))
                used_imgs.append(fig_file)

    if ch.get("signature"):
        parts.append(f'<p class="signature">{html.escape(ch["signature"])}</p>')

    parts.append(END_ORNAMENT_SVG)

    if fn_list:
        parts.append('<section class="footnotes" epub:type="footnotes">')
        parts.append('  <h2 class="footnotes-heading">注 释</h2>')
        for fid, idx, ftext in fn_list:
            if fid not in used_fns:
                print(f"  [WARN] Unused footnote in {chapter_id}: {fid}")
                continue
            parts.append(
                f'  <aside class="footnote" epub:type="footnote" id="fn-{fid}">'
                f'<p><a class="fn-back" href="#fnref-{fid}">[{idx}]</a>{html.escape(ftext)}</p>'
                f"</aside>"
            )
        parts.append("</section>")

    return xhtml_doc(ch["title"], "\n".join(parts)), used_imgs, len(used_fns)


def build_nav_xhtml(toc_tree: list) -> str:
    """Build EPUB 3 navigation document with volume nesting."""
    li_parts = []
    for item in toc_tree:
        href = f"{item['id']}.xhtml"
        title = html.escape(item["toc_title"])
        if item.get("children"):
            child_lis = "\n".join(
                f'        <li class="toc-sub"><a href="{c["id"]}.xhtml">{html.escape(c["toc_title"])}</a></li>'
                for c in item["children"]
            )
            li_parts.append(
                f'      <li><a href="{href}">{title}</a>\n'
                f'        <ol>\n{child_lis}\n        </ol>\n'
                f'      </li>'
            )
        else:
            li_parts.append(f'      <li><a href="{href}">{title}</a></li>')

    body = f"""<nav epub:type="toc" id="toc">
  <h1>目 录</h1>
  <ol>
{chr(10).join(li_parts)}
  </ol>
</nav>
<nav epub:type="landmarks" id="landmarks" hidden="hidden">
  <h2>导览</h2>
  <ol>
    <li><a epub:type="cover" href="cover.xhtml">封面</a></li>
    <li><a epub:type="titlepage" href="titlepage.xhtml">书名页</a></li>
    <li><a epub:type="frontmatter" href="intro.xhtml">导读</a></li>
    <li><a epub:type="bodymatter" href="vol01_01_songyouji.xhtml">正文</a></li>
  </ol>
</nav>"""
    return xhtml_doc("目录", body)


def build_toc_ncx(toc_tree: list) -> str:
    nav_points = []
    play_order = 1
    for item in toc_tree:
        pid = f"navPoint-{play_order}"
        curr_order = play_order
        play_order += 1
        children_xml = []
        for c in item.get("children", []):
            cpid = f"navPoint-{play_order}"
            children_xml.append(
                f'      <navPoint id="{cpid}" playOrder="{play_order}">\n'
                f'        <navLabel><text>{html.escape(c["toc_title"])}</text></navLabel>\n'
                f'        <content src="text/{c["id"]}.xhtml"/>\n'
                f'      </navPoint>'
            )
            play_order += 1
        child_block = ("\n" + "\n".join(children_xml) + "\n    ") if children_xml else ""
        nav_points.append(
            f'    <navPoint id="{pid}" playOrder="{curr_order}">\n'
            f'      <navLabel><text>{html.escape(item["toc_title"])}</text></navLabel>\n'
            f'      <content src="text/{item["id"]}.xhtml"/>{child_block}</navPoint>'
        )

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
{chr(10).join(nav_points)}
  </navMap>
</ncx>
"""


def build_content_opf(spine_ids: list, used_images: list) -> str:
    modified = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    manifest = [
        '    <item id="nav" href="text/nav.xhtml" media-type="application/xhtml+xml" properties="nav"/>',
        '    <item id="ncx" href="toc.ncx" media-type="application/x-dtbncx+xml"/>',
        '    <item id="css" href="styles/main.css" media-type="text/css"/>',
        '    <item id="cover-image" href="images/cover_upper.jpg" media-type="image/jpeg" properties="cover-image"/>',
    ]
    for _, dst_name, mime in FONT_FILES:
        fid = "font-" + re.sub(r"[^a-zA-Z0-9]+", "-", dst_name).lower()
        manifest.append(f'    <item id="{fid}" href="fonts/{dst_name}" media-type="{mime}"/>')

    for img_fn in sorted(set(used_images)):
        iid = "img-" + re.sub(r"[^a-zA-Z0-9]+", "-", img_fn).lower()
        manifest.append(f'    <item id="{iid}" href="images/{img_fn}" media-type="image/jpeg"/>')

    for sid in spine_ids:
        manifest.append(f'    <item id="{sid}" href="text/{sid}.xhtml" media-type="application/xhtml+xml"/>')

    spine_lines = [f'    <itemref idref="{sid}"/>' for sid in spine_ids]

    return f"""<?xml version="1.0" encoding="UTF-8"?>
<package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="bookid" xml:lang="{BOOK_META['language']}">
  <metadata xmlns:dc="http://purl.org/dc/elements/1.1/">
    <dc:identifier id="bookid">{BOOK_META['identifier']}</dc:identifier>
    <dc:title>{html.escape(BOOK_META['title'])}</dc:title>
    <dc:creator>{html.escape(BOOK_META['author'])}</dc:creator>
    <dc:contributor>{html.escape(BOOK_META['translator'])}</dc:contributor>
    <dc:language>{BOOK_META['language']}</dc:language>
    <dc:date>{BOOK_META['date']}</dc:date>
    <dc:description>{html.escape(BOOK_META['description'])}</dc:description>
    <meta property="dcterms:modified">{modified}</meta>
    <meta name="cover" content="cover-image"/>
  </metadata>
  <manifest>
{chr(10).join(manifest)}
  </manifest>
  <spine toc="ncx">
{chr(10).join(spine_lines)}
  </spine>
  <guide>
    <reference type="cover" title="封面" href="text/cover.xhtml"/>
    <reference type="toc" title="目录" href="text/nav.xhtml"/>
    <reference type="text" title="正文" href="text/vol01_01_songyouji.xhtml"/>
  </guide>
</package>
"""


def subset_fonts(all_text: str, out_fonts_dir: Path):
    chars = set(all_text)
    # Add full ASCII printable + common Chinese punctuation + digits
    chars.update(chr(c) for c in range(32, 127))
    chars.update("，。、；：？！“”‘’（）《》【】—…·「」『』〔〕～·■□")
    text_str = "".join(sorted(chars))
    print(f"Subsetting 4 fonts to {len(chars)} unique characters...")

    for src_name, dst_name, _ in FONT_FILES:
        src_path = FONTS_SRC / src_name
        dst_path = out_fonts_dir / dst_name
        args = [
            str(src_path),
            f"--text={text_str}",
            f"--output-file={dst_path}",
            "--layout-features=*",
            "--glyph-names",
            "--symbol-cmap",
            "--legacy-cmap",
            "--notdef-glyph",
            "--notdef-outline",
            "--recommended-glyphs",
            "--name-IDs=*",
            "--name-legacy",
            "--name-languages=*",
        ]
        subset.main(args)
        print(f"  {dst_name}: {dst_path.stat().st_size / 1024:.1f} KB")


def validate_epub(epub_path: Path):
    print("\nRunning strict EPUB 3 validation...")
    with zipfile.ZipFile(epub_path, "r") as zf:
        names = zf.namelist()
        assert names[0] == "mimetype", "mimetype must be first!"
        info0 = zf.getinfo("mimetype")
        assert info0.compress_type == zipfile.ZIP_STORED, "mimetype must be uncompressed!"
        assert zf.read("mimetype").decode("ascii") == "application/epub+zip"

        # Check OPF namespace
        opf_xml = zf.read("OEBPS/content.opf").decode("utf-8")
        assert 'xmlns="http://www.idpf.org/2007/opf"' in opf_xml, "Bad OPF namespace!"

        all_img_refs = 0
        all_fn_refs = 0
        for name in names:
            if name.endswith((".xhtml", ".xml", ".opf", ".ncx")):
                raw = zf.read(name).decode("utf-8")
                ET.fromstring(raw)  # XML well-formedness check
                if name.endswith(".xhtml"):
                    # Verify no leaked [fn:...] markers
                    assert "[fn:" not in raw, f"Unresolved [fn:] marker in {name}!"
                    # Verify every image exists in zip
                    for src in re.findall(r'src="\.\./images/([^"]+)"', raw):
                        assert f"OEBPS/images/{src}" in names, f"Missing image {src} in {name}!"
                        all_img_refs += 1
                    # Verify every noteref href matches an aside id
                    refs = set(re.findall(r'href="#(fn-[^"]+)"', raw))
                    asides = set(re.findall(r'id="(fn-[^"]+)"', raw))
                    assert refs == asides, f"Footnote mismatch in {name}: {refs ^ asides}"
                    all_fn_refs += len(refs)

    size_mb = epub_path.stat().st_size / (1024 * 1024)
    print(f"  [PASS] XML well-formedness: 100% ({len(names)} files)")
    print(f"  [PASS] Footnote anchors: {all_fn_refs} popup footnotes matched 1-to-1")
    print(f"  [PASS] Archival images: {all_img_refs} embedded & verified (including cover)")
    print(f"  [PASS] EPUB size: {size_mb:.2f} MB (Send to Kindle web/app limit: 200 MB)")
    assert size_mb < 195.0, f"EPUB exceeds 195 MB limit: {size_mb:.2f} MB"


def main():
    if BUILD_DIR.exists():
        shutil.rmtree(BUILD_DIR)
    oebps = BUILD_DIR / "OEBPS"
    text_dir = oebps / "text"
    styles_dir = oebps / "styles"
    fonts_dir = oebps / "fonts"
    images_dir = oebps / "images"
    meta_inf = BUILD_DIR / "META-INF"
    for d in (text_dir, styles_dir, fonts_dir, images_dir, meta_inf):
        d.mkdir(parents=True, exist_ok=True)

    # 1. Write container.xml & CSS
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
    (styles_dir / "main.css").write_text(MAIN_CSS, encoding="utf-8")

    # 2. Generate frontmatter XHTML
    spine_ids = ["cover", "titlepage", "intro", "preface"]
    toc_tree = [
        {"id": "intro", "toc_title": INTRO_CHAPTER["toc_title"]},
        {"id": "preface", "toc_title": PREFACE_CHAPTER["toc_title"]},
    ]

    all_xhtml_texts = []
    used_images = []
    total_fns = 0
    total_chars = 0

    def write_xhtml(sid: str, content: str):
        (text_dir / f"{sid}.xhtml").write_text(content, encoding="utf-8")
        all_xhtml_texts.append(content)

    write_xhtml("cover", build_cover_xhtml())
    write_xhtml("titlepage", build_titlepage_xhtml())
    write_xhtml("intro", build_intro_xhtml())

    pref_html, pref_imgs, pref_fns = build_chapter_xhtml(PREFACE_CHAPTER, "preface")
    write_xhtml("preface", pref_html)
    used_images.extend(pref_imgs)
    total_fns += pref_fns

    # 3. Generate Volumes 1–4
    for vol in VOLUMES:
        spine_ids.append(vol["id"])
        write_xhtml(vol["id"], build_volume_cover_xhtml(vol))

        vol_node = {"id": vol["id"], "toc_title": vol["toc_title"], "children": []}
        for cid, ch_title, _, json_file in vol["chapters"]:
            if cid == "vol01_01_songyouji":
                ch_data = SONGYOUJI_CHAPTER
            else:
                ch_data = json.loads((BOOK_DATA_DIR / json_file).read_text(encoding="utf-8"))
                ch_data.setdefault("kicker", vol["toc_title"])

            extra_figs = UPPER_FIGURES.get(cid, {})
            ch_html, ch_imgs, ch_fns = build_chapter_xhtml(ch_data, cid, extra_figures=extra_figs)
            write_xhtml(cid, ch_html)
            spine_ids.append(cid)
            vol_node["children"].append({"id": cid, "toc_title": ch_title})
            used_images.extend(ch_imgs)
            total_fns += ch_fns

            # Count Chinese prose characters
            for p in ch_data["paragraphs"]:
                if isinstance(p, str):
                    total_chars += len(re.sub(r"\[fn:[^\]]+\]|\s+", "", p))
                elif isinstance(p, dict) and p.get("lines"):
                    total_chars += sum(len(l) for l in p["lines"])

            print(f"  Built {cid}: {ch_title} ({len(ch_data['paragraphs'])} paras, {ch_fns} fns, {len(ch_imgs)} figs)")

        toc_tree.append(vol_node)

    # 4. Write nav.xhtml, toc.ncx, content.opf
    nav_html = build_nav_xhtml(toc_tree)
    write_xhtml("nav", nav_html)
    (oebps / "toc.ncx").write_text(build_toc_ncx(toc_tree), encoding="utf-8")
    (oebps / "content.opf").write_text(build_content_opf(spine_ids, used_images), encoding="utf-8")

    # 5. Copy cover & all used archival images
    shutil.copy2(COVER_SRC, images_dir / "cover_upper.jpg")
    for img_fn in sorted(set(used_images)):
        src_img = FIGS_SRC / img_fn
        if not src_img.exists():
            raise FileNotFoundError(f"Missing processed archival image: {src_img}")
        shutil.copy2(src_img, images_dir / img_fn)

    # 6. Subset all 4 fonts to the exact Unicode charset
    plain_text = re.sub(r"<[^>]+>", "", "\n".join(all_xhtml_texts))
    subset_fonts(html.unescape(plain_text), fonts_dir)

    # 7. Package EPUB 3 (mimetype first, uncompressed)
    if OUT_EPUB.exists():
        OUT_EPUB.unlink()
    with zipfile.ZipFile(OUT_EPUB, "w") as zf:
        zf.writestr("mimetype", "application/epub+zip", compress_type=zipfile.ZIP_STORED)
        for p in sorted(BUILD_DIR.rglob("*")):
            if p.is_file():
                rel = p.relative_to(BUILD_DIR).as_posix()
                zf.write(p, rel, compress_type=zipfile.ZIP_DEFLATED)

    print(f"\nBuilt {OUT_EPUB.name}: {len(spine_ids)} spine items, {total_chars:,} chars, {total_fns} footnotes, {len(set(used_images))} archival images.")
    validate_epub(OUT_EPUB)


if __name__ == "__main__":
    main()
