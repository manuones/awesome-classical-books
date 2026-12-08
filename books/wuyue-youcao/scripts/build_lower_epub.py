#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Build and validate 《五岳游草（下册）》 (卷五至卷七、卷十一至卷十二) EPUB 3 for Kindle (KFX).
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

from lower_figures import LOWER_FIGURES
from build_epub import (
    FONT_FILES,
    MAIN_CSS,
    MOUNTAIN_ORNAMENT_SVG,
    END_ORNAMENT_SVG,
    xhtml_doc,
)
from build_upper_epub import (
    render_archival_figure,
    render_inline_text,
    build_volume_cover_xhtml,
    build_chapter_xhtml,
    build_toc_ncx as _upper_build_toc_ncx,
    subset_fonts,
    validate_epub,
)

ROOT = Path("/Users/manu/Code/AntiGProject/Kindle")
FONTS_SRC = ROOT / "fonts"
COVER_SRC = ROOT / "assets" / "cover_lower.jpg"
FIGS_SRC = ROOT / "assets" / "lower_figs"
BOOK_DATA_DIR = ROOT / "src" / "book_data_lower"
BUILD_DIR = ROOT / "build" / "lower_epub_stage"
OUT_EPUB = ROOT / "五岳游草（下册）.epub"

BOOK_META = {
    "title": "五岳游草（下册）",
    "full_title": "五岳游草 · 下册",
    "subtitle": "现代全译精注 · 古刻舆图与早期影像珍藏本",
    "author": "〔明〕王士性",
    "translator": "Antigravity 精译精注",
    "language": "zh-CN",
    "identifier": "urn:uuid:5df1aecd-2375-470b-ae53-d41b589f39ae",
    "date": "2026-12-07",
    "description": "明代人文地理学家、散文家王士性《五岳游草》现代白话全译精注本下册，收录清康熙原刊本卷五《蜀游》、卷六《楚游》、卷七《滇粤游》及卷十一、卷十二《杂志》共十六篇，随文精配清康熙原刊本山川版画舆图与1899—1920年代黑白摄影珍稀旧影。",
}

VOLUMES = [
    {
        "id": "vol05_cover",
        "num": "卷 五",
        "title": "蜀 游",
        "toc_title": "卷五 · 蜀游",
        "summary": "收录王士性万历间出使巴蜀之纪行四篇，自秦岭栈道入剑门、游成都锦官城、登峨眉金顶观佛光，复出瞿塘巫峡直抵夷陵，气势雄阔。",
        "json_file": "vol05.json",
        "chapters": [
            ("vol05_01_rushu_shang", "入蜀记上", "秦岭栈道 · 汉中广元至成都"),
            ("vol05_02_rushu_zhong", "入蜀记中", "蜀都成都 · 浣花溪武侯祠草堂"),
            ("vol05_03_rushu_xia", "入蜀记下", "嘉定顺流 · 瞿塘巫峡至夷陵"),
            ("vol05_04_you_emeishan", "游峨眉山记", "四川峨眉 · 白水寺金顶佛光"),
        ],
    },
    {
        "id": "vol06_cover",
        "num": "卷 六",
        "title": "楚 游",
        "toc_title": "卷六 · 楚游",
        "summary": "收录王士性游历荆楚与江右名山大川四篇，登太和武当金顶、探匡庐瀑布书院、泛鄱阳洞庭楚江，并凭吊襄阳历代先贤遗迹。",
        "json_file": "vol06.json",
        "chapters": [
            ("vol06_01_taiheshan", "太和山游记", "湖北武当 · 紫霄南岩天柱金顶"),
            ("vol06_02_lushan", "庐山游记", "江西九江 · 开先白鹿五老天池"),
            ("vol06_03_chujiang", "楚江识行", "赣鄂湘水路 · 鄱阳黄鹤洞庭"),
            ("vol06_04_diaoxiang", "吊襄文", "湖北襄阳 · 习池岘山隆中鹿门"),
        ],
    },
    {
        "id": "vol07_cover",
        "num": "卷 七",
        "title": "滇 粤 游",
        "toc_title": "卷七 · 滇粤游",
        "summary": "收录王士性巡按岭南、远赴西南边陲所作名篇六题，历览桂林漓江诸岩、端州七星岩、昆明滇池太华、九鼎山、大理点苍雪峰与宾川鸡足佛国。",
        "json_file": "vol07.json",
        "chapters": [
            ("vol07_01_guihai_zhixu", "桂海志续", "广西桂林 · 独秀叠彩七星漓江"),
            ("vol07_02_you_qixingyan", "游七星岩记", "广东肇庆 · 端州沥湖石室玉壶"),
            ("vol07_03_fanzhou_kunmingchi", "泛舟昆明池历太华诸峰记", "云南昆明 · 滇池太华罗汉二庵"),
            ("vol07_04_you_jiudingshan", "游云南九鼎山记", "云南祥云 · 九鼎悬阁龙首塔"),
            ("vol07_05_diancangshan", "点苍山记", "云南大理 · 十九峰十八溪洱海"),
            ("vol07_06_you_jizushan", "游鸡足山记", "云南宾川 · 华首门迦叶道场"),
        ],
    },
    {
        "id": "vol11_cover",
        "num": "卷 十 一",
        "title": "杂 志 上",
        "toc_title": "卷十一 · 杂志上",
        "summary": "收录王士性晚年融汇平生万里行脚所撰人文地理总论四门——地脉、形胜、风土、夷习，纵论天下三大龙脉、南北省会格局与西南民族风俗。",
        "json_file": "vol11_12.json",
        "chapters": [
            ("vol11_01_zazhi_shang", "杂志上卷", "地脉 · 形胜 · 风土 · 夷习"),
        ],
    },
    {
        "id": "vol12_cover",
        "num": "卷 十 二",
        "title": "杂 志 下",
        "toc_title": "卷十二 · 杂志下",
        "summary": "收录王士性品评天下名胜与博物掌故十七门——胜概、矶岛、陵墓、洞壑、古木、古迹、碑刻、楼阁、书院、刹宇、蛊毒、仙佛、功德、物产、奇石、温泉、声音。",
        "json_file": "vol11_12.json",
        "chapters": [
            ("vol12_01_zazhi_xia", "杂志下卷", "胜概 · 矶岛 · 书院 · 奇石 · 温泉等十七门"),
        ],
    },
]


def build_cover_xhtml() -> str:
    body = (
        '<div class="cover-wrap">'
        '<img src="../images/cover_lower.jpg" alt="五岳游草（下册）封面"/>'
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
    <p class="book-author" style="font-size:0.86em; color:#6B6257; margin-top:0.8em;">收录：卷五《蜀游》· 卷六《楚游》· 卷七《滇粤游》· 卷十一至十二《杂志》（共十六篇）</p>
  </div>
</div>
<div class="kindle-tip">
  <p class="tip-title">Kindle 悦读提示</p>
  <p class="tip-body">本书已内嵌思源宋体（正文）与霞鹜文楷（标题、图注与卷扉页）。在 Kindle 上打开后，请点击页面顶部 <strong>Aa → 字体 → 出版商字体</strong>，以获得最佳古雅排版观感。文中红色上标数字支持 Kindle 原生弹窗注释，轻点即可查阅；书中插图皆为清康熙原刊本木刻舆图与晚清民国早期实拍黑白旧影，轻点图片可全屏缩放细赏。</p>
</div>"""
    return xhtml_doc(BOOK_META["title"], body)


def build_nav_xhtml(toc_tree: list) -> str:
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
    <li><a epub:type="bodymatter" href="vol05_01_rushu_shang.xhtml">正文</a></li>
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
        '    <item id="cover-image" href="images/cover_lower.jpg" media-type="image/jpeg" properties="cover-image"/>',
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
    <reference type="text" title="正文" href="text/vol05_01_rushu_shang.xhtml"/>
  </guide>
</package>
"""


def normalize_footnotes(raw_fns):
    """Convert dict {id: text} or list of dicts into list of (id, text) tuples."""
    if isinstance(raw_fns, dict):
        return list(raw_fns.items())
    return raw_fns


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

    # Load all chapter JSONs keyed by chapter id
    chapters_by_id = {}
    for jf in ("vol05.json", "vol06.json", "vol07.json", "vol11_12.json"):
        arr = json.loads((BOOK_DATA_DIR / jf).read_text(encoding="utf-8"))
        for ch in arr:
            ch["footnotes"] = normalize_footnotes(ch.get("footnotes", []))
            chapters_by_id[ch["id"]] = ch

    # 2. Generate frontmatter XHTML
    spine_ids = ["cover", "titlepage"]
    toc_tree = []

    all_xhtml_texts = []
    used_images = []
    total_fns = 0
    total_chars = 0

    def write_xhtml(sid: str, content: str):
        (text_dir / f"{sid}.xhtml").write_text(content, encoding="utf-8")
        all_xhtml_texts.append(content)

    write_xhtml("cover", build_cover_xhtml())
    write_xhtml("titlepage", build_titlepage_xhtml())

    # 3. Generate Volumes 5, 6, 7, 11, 12
    for vol in VOLUMES:
        # Adapt tuple length for build_volume_cover_xhtml (expects 4-tuples)
        vol_for_cover = dict(vol)
        vol_for_cover["chapters"] = [(cid, t, note, None) for cid, t, note in vol["chapters"]]
        spine_ids.append(vol["id"])
        write_xhtml(vol["id"], build_volume_cover_xhtml(vol_for_cover))

        vol_node = {"id": vol["id"], "toc_title": vol["toc_title"], "children": []}
        for cid, ch_title, _ in vol["chapters"]:
            ch_data = chapters_by_id[cid]
            ch_data.setdefault("kicker", vol["toc_title"])

            extra_figs = LOWER_FIGURES.get(cid, {})
            ch_html, ch_imgs, ch_fns = build_chapter_xhtml(ch_data, cid, extra_figures=extra_figs)
            write_xhtml(cid, ch_html)
            spine_ids.append(cid)
            vol_node["children"].append({"id": cid, "toc_title": ch_title})
            used_images.extend(ch_imgs)
            total_fns += ch_fns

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
    shutil.copy2(COVER_SRC, images_dir / "cover_lower.jpg")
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
