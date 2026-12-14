# -*- coding: utf-8 -*-
"""build_en_ai.py — 生成 site/en/ai.html（计算与人工智能基础 · 详解版）

正文数据在 ai_data_a.py（M1–M3）与 ai_data_b.py（M4–M7），这里只做渲染：
  · 每个模块一个 <section class="unit">，七个 = en.js 的七格进度
  · 每条知识点：.sect-h 小标题 + 正文段落 + 可选列表 / 表格 / 代码 + 「要掌握」底线
  · 页首 hero、课程地图、知识点总表、说明与页脚
用：python tools/build_en_ai.py
"""
import html
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nav_shared import build_nav
import ai_data_a as A
import ai_data_b as B

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "site", "en", "ai.html")

MODULES = [A.M1, A.M2, A.M3, B.M4, B.M5, B.M6, B.M7]


def esc(t):
    return html.escape(t, quote=False)


def render_pt(m, k, p):
    out = ['<div class="sect-h" id="%s-%d">%d. %s<span class="pgx">%s</span></div>'
           % (m["id"], k, k, p["h"], p["lv"])]
    for para in p.get("p", []):
        out.append("<p>%s</p>" % para)
    if p.get("ul"):
        out.append('<ul class="tight">%s</ul>' % "".join("<li>%s</li>" % x for x in p["ul"]))
    tb = p.get("table")
    if tb:
        head = "".join("<th>%s</th>" % c for c in tb["head"])
        rows = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % c for c in r) for r in tb["rows"])
        out.append('<table><thead><tr>%s</tr></thead><tbody>%s</tbody></table>' % (head, rows))
        if tb.get("cap"):
            out.append('<p class="tcap">%s</p>' % tb["cap"])
    code = p.get("code")
    if code:
        lang, text = code
        out.append('<div class="codebox"><pre><code>%s</code></pre></div>' % esc(text))
    if p.get("note"):
        out.append('<div class="callout"><p><b>留意</b>：%s</p></div>' % p["note"])
    out.append('<p class="own"><b>要掌握</b>：%s</p>' % p["own"])
    return "".join(out)


def render_module(m):
    out = ['<section class="unit" id="%s" data-title="M%d · %s">' % (m["id"], m["no"], esc(m["title"]))]
    out.append('<div class="uhead"><div class="uno">%02d</div>'
               '<div class="ut"><h2 class="u2t">%s<span class="uzh">%s</span></h2>'
               '<p class="usub">%d 个知识点 · %d 学时 · %s</p></div>'
               '<div class="ubadges"><button class="btn-done" data-unit="%s" type="button">标记已学</button></div></div>'
               % (m["no"], esc(m["title"]), esc(m["ch"]), len(m["pts"]), m["hours"], esc(m["tag"]), m["id"]))
    out.append('<p class="lead">%s</p>' % m["lead"])
    out.extend(render_pt(m, k, p) for k, p in enumerate(m["pts"], 1))
    if m.get("tips"):
        out.append('<div class="callout warn"><p><b>这个模块最容易踩的坑</b></p><ul>%s</ul></div>'
                   % "".join("<li>%s</li>" % t for t in m["tips"]))
    out.append("</section>")
    return "".join(out)


def render_map():
    cards = []
    for m in MODULES:
        cards.append('<a class="stm-mc" href="#%s"><span class="stm-mk">M%d</span>'
                     '<b>%s</b><span class="stm-md">%d 个知识点 · %d 学时</span></a>'
                     % (m["id"], m["no"], esc(m["title"]), len(m["pts"]), m["hours"]))
    return ('<div class="sec-t"><h2 id="map">课程地图</h2><em>七个模块，按大纲顺序</em></div>'
            '<div class="stm-map">%s</div>' % "".join(cards))


def render_table():
    rows = []
    for m in MODULES:
        for k, p in enumerate(m["pts"], 1):
            rows.append('<tr><td class="c"><a href="./ai.html#%s-%d">M%d-%d</a></td><td>%s</td><td>%s</td></tr>'
                        % (m["id"], k, m["no"], k, p["h"], p["lv"]))
    return ('<div class="sec-t"><h2 id="all">知识点总表</h2><em>%d 条，按模块编号</em></div>'
            '<table><thead><tr><th>编号</th><th>知识点</th><th>层级</th></tr></thead><tbody>%s</tbody></table>'
            % (sum(len(m["pts"]) for m in MODULES), "".join(rows)))


HEAD = """<!DOCTYPE html>
<html lang="zh-CN" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>计算与人工智能基础 · 七模块详解 · 课程学习站</title>
<meta name="description" content="计算与人工智能基础详解：按课程大纲 M1–M7 逐条讲透 46 个知识点——每条给定义与机制、量级与公式、可跑的代码或对照表，最后落到「要掌握」的底线。覆盖大模型与提示工程、计算思维与系统、Python 与数据处理、机器学习与神经网络、AI 应用开发、安全伦理与综合作品，共 60 学时。">
<meta name="theme-color" content="#060d1a">
<meta name="color-scheme" content="dark light">
<script src="../js/boot.js"></script>
<link rel="stylesheet" href="../acm/assets/shell.css">
<link rel="stylesheet" href="../acm/assets/content.css">
<link rel="stylesheet" href="./ex.css">
<link rel="stylesheet" href="./stm32.css">
<link rel="stylesheet" href="./ai.css">
</head>
<body data-book="ai">
<div class="app">
  <aside class="side" id="side">
    <div class="side-top">
      <a class="brand" href="./index.html">
        <span class="brand-mark is-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 6.5c-1.75-1.3-3.5-1.85-5.3-1.65a.95.95 0 0 0-.85.95v9.9c0 .62.53 1.09 1.15 1.02 1.55-.16 3.1.28 4.45 1.24.32.23.74.23 1.06 0 1.35-.96 2.9-1.4 4.45-1.24.62.07 1.15-.4 1.15-1.02 V5.8a.95.95 0 0 0-.85-.95c-1.8-.2-3.55.35-5.3 1.65z" fill="currentColor" fill-opacity=".96"/><path d="M12 7.7v9.4" stroke="rgba(20,40,90,.45)" stroke-width="1" stroke-linecap="round"/></svg></span>
        <span class="brand-txt"><b>课程学习站</b><small>高数 · 四六级 · 电子 · AI</small></span>
      </a>
      <button class="side-x" id="sideX" type="button" aria-label="收起侧栏">✕</button>
    </div>
    <div class="side-search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>
      <input id="sideSearch" type="search" placeholder="搜模块、知识点、概念…" autocomplete="off" aria-label="搜索">
      <kbd>Ctrl K</kbd>
    </div>
    %%NAV%%
    <div class="side-foot">
      <div class="side-tools">
        <a class="mini-btn" href="./ai.html">AI 导论</a>
        <a class="mini-btn" href="./de.html">数电</a>
        <a class="mini-btn" href="./b1.html">大学英语</a>
      </div>
    </div>
  </aside>

  <div class="main">
    <header class="top" id="top">
      <button class="burger" id="burger" type="button" aria-label="打开目录">☰</button>
      <div class="crumb"><a href="../index.html">校园主页</a><span class="sep">/</span><a href="./index.html">课程学习站</a><span class="sep">/</span><span class="cur">计算与人工智能基础</span></div>
      <div class="top-r">
        <a class="top-btn home-btn" href="../index.html" title="回到网站主页"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10.6 12 4l8 6.6"/><path d="M6.4 9.4V19a1 1 0 0 0 1 1h3.1v-4.6h3v4.6h3.1a1 1 0 0 0 1-1V9.4"/></svg><span class="tl">返回主页</span></a>
        <button class="top-btn" id="themeBtn" type="button" title="切换深浅色"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="12" cy="12" r="4"/><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6l1.4 1.4M17 17l1.4 1.4M18.4 5.6 17 7M7 17l-1.4 1.4"/></svg><span class="tl">浅色</span></button>
        <a class="top-btn" href="./de.html"><span class="tl">数电</span></a>
      </div>
    </header>
    <button class="to-top" id="toTop" type="button" aria-label="回到顶部" title="回到顶部"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg></button>
    <div class="scroll" id="scroll">
      <div class="readbar"><i id="readBar"></i></div>
      <div class="view">
        <div class="stage">
          <article class="doc doc-study" id="doc">
%%BODY%%
          </article>
        </div>
        <aside class="rail" id="rail">
          <div class="rail-in"><div class="rail-t">本页目录</div><nav id="tocList"></nav></div>
        </aside>
      </div>
    </div>
  </div>
</div>
<div class="mask" id="mask"></div>
<script src="./en.js"></script>
<script src="./bg.js"></script>
<script src="./skin.js"></script>
</body>
</html>
"""


def main():
    total = sum(len(m["pts"]) for m in MODULES)
    body = ['<header class="hero"><div class="eyebrow">AI · 计算与人工智能基础</div>'
            '<h1>七个模块，<span>%d 条讲透</span></h1>'
            '<p>按课程大纲 M1–M7 逐条展开：每条给<b>定义与机制</b>，配<b>量级、公式、对照表或可跑的代码</b>，'
            '最后收在<b>「要掌握」</b>那一行——答不上来就说明这条还没过。不排周计划，需要查就按模块翻，或者直接搜关键词。</p>'
            '<p style="margin-top:14px"><a class="mini-btn" href="#map">先看课程地图 →</a>'
            '<a class="mini-btn" href="#all">知识点总表 →</a></p>'
            '<div class="hero-stats"><div><b>7</b><span>模块</span></div>'
            '<div><b>%d</b><span>知识点</span></div>'
            '<div><b>60</b><span>学时</span></div>'
            '<div><b>10</b><span>覆盖章节</span></div></div></header>'
            % (total, total)]

    body.append('<div class="callout ok"><p><b>怎么用这一页：</b>当作可查的讲解，不是教材。'
                '每个模块先读 lead，再按顺序过知识点；表格用来对照，代码块可以直接复制去跑，'
                '「要掌握」是这一条的过关线。模块底部「最容易踩的坑」是同类项目里真出过错的地方，别跳过。</p></div>')

    body.append(render_map())
    body.extend(render_module(m) for m in MODULES)
    body.append(render_table())

    body.append('<div class="callout"><p><b>说明：</b>模块划分、知识点条目与学时依据课程大纲（M1–M7，60 学时，第 1–10 章）；'
                '每条的定义、量级、公式、代码与例子是按原意展开的讲解，不增加大纲之外的考点。'
                '代码为最小示例（标 python / bash 的可直接跑，标 text 的是提示词或伪代码），量级取常见设备的典型值，'
                '用于建立直觉而非精确基准。</p></div>')
    body.append('<div class="home-foot"><span>© 2026 校园主页 · 课程学习站 · 纯静态页面，不收集任何数据</span>'
                '<span>计算与人工智能基础：7 模块 · %d 知识点 · 60 学时</span></div>' % total)

    page = HEAD.replace("%%NAV%%", build_nav("./b1.html", "ai")).replace("%%BODY%%", "".join(body))
    io.open(OUT, "w", encoding="utf-8").write(page)
    print("wrote", OUT, len(page))


if __name__ == "__main__":
    main()
