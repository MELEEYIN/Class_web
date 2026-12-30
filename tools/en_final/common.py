# -*- coding: utf-8 -*-
"""大学英语 B1 期末复习页的公共积木：模块、卡片、表格与页面外壳。"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))  # repo/
SITE = os.path.join(ROOT, "site")
EN = os.path.join(SITE, "en")


# ------------------------------------------------------------------ 结构
def mod(tag, title, sub, inner, mid=None):
    idattr = ' id="%s"' % mid if mid else ""
    if isinstance(inner, (tuple, list)):
        inner = "".join(inner)
    return (
        '<div class="mod"%s>\n<h3><span class="mtag">%s</span>%s<span class="msub">%s</span></h3>\n%s\n</div>'
        % (idattr, tag, title, sub, inner)
    )


def unit_head(uno, title, zh, sub, uid):
    return (
        '<div class="uhead">\n'
        '  <div class="uno">%s</div>\n'
        '  <div class="ut"><h2 class="u2t">%s<span class="uzh">%s</span></h2>\n'
        '  <p class="usub">%s</p></div>\n'
        '  <div class="ubadges"><button class="btn-done" type="button" data-unit="%s">标记已学</button></div>\n'
        "</div>" % (uno, title, zh, sub, uid)
    )


def qk_block(uid, keys, fails, points, time, col3="考试怎么用"):
    k = "".join("<li>%s</li>" % x for x in keys)
    f = "".join("<p>%s</p>" % x for x in fails)
    p = "".join(
        '<li><span class="qk-vt">%s</span><span class="qk-vd">%s</span></li>' % (a, b) for a, b in points
    )
    return (
        '<div class="mod qk" id="%s-qk">\n'
        '<h3><span class="mtag">M0</span>15 分钟速览<span class="msub">先看这一块，再决定要不要逐节细读</span></h3>\n'
        '<div class="qk-grid">\n'
        '<div class="qk-c"><b>必背三条</b><ol>%s</ol></div>\n'
        '<div class="qk-c"><b>高频失分</b>%s<p class="qk-time">建议用时　%s</p></div>\n'
        '<div class="qk-c"><b>%s</b><ul class="qk-v">%s</ul></div>\n'
        "</div>\n</div>" % (uid, k, f, time, col3, p)
    )


def essay(n, prompt, guide, paras, notes, level=""):
    """议论文范文卡：prompt/guide 常显；paras/notes 在「遮住解答」时隐藏。"""
    lv = '<span class="eg-lv">%s</span>' % level if level else ""
    ps = "".join(
        '<p class="essay-p"><span class="essay-tag">%s</span>%s</p>' % (tag, text) for tag, text in paras
    )
    return (
        '<div class="eg essay">\n'
        '<div class="eg-h"><span class="eg-n">范文 %d</span>%s<b>题目</b>'
        '<button class="chip act" type="button" data-veil>遮住解答</button></div>\n'
        '<p class="eg-q">%s%s</p>\n'
        '<div class="eg-s">%s</div>\n'
        '<div class="eg-t">%s</div>\n'
        "</div>" % (n, lv, prompt, guide, ps, notes)
    )


def ex_card(n, q, a_html, tip, tag="", qtag="先自己做，再展开答案"):
    """通用折叠答案卡（复用 math.css 的 .ex / details.ex-a）。"""
    ntag = '<span class="qz-tag sc">%s</span>' % tag if tag else ""
    return (
        '<div class="ex">\n'
        '<div class="ex-h"><span class="ex-n">练 %d</span>%s%s</div>\n'
        '<p class="ex-q">%s</p>\n'
        '<details class="ex-a"><summary>展开答案与解析</summary>\n'
        '<div class="ex-a-body">%s\n<p class="ex-t">%s</p></div>\n'
        "</details>\n</div>" % (n, ntag, qtag, q, a_html, tip)
    )


def memo_table(rows, col1="34%", col2="66%"):
    trs = []
    for k, v in rows:
        trs.append('<tr data-mf="1"><td class="k">%s</td><td class="v">%s</td></tr>' % (k, v))
    return (
        '<table class="memo"><colgroup><col style="width:%s"><col style="width:%s"></colgroup>'
        '<thead><tr><th>词 / 词组</th><th>释义 · 搭配 / 例句</th></tr></thead><tbody>%s</tbody></table>'
        % (col1, col2, "".join(trs))
    )


def fxgrp(gid, title, note, inner):
    return (
        '<div class="fxgrp" id="%s">\n<h4>%s<em>%s</em></h4>\n%s\n</div>'
        % (gid, title, note, inner)
    )


def bullets(items, cls=""):
    return '<ul%s>%s</ul>' % (' class="%s"' % cls if cls else "", "".join("<li>%s</li>" % x for x in items))


# ------------------------------------------------------------------ 外壳
def _favicon():
    s = open(os.path.join(EN, "math-formula.html"), encoding="utf-8").read()
    m = re.search(r'<link rel="icon" href="[^"]*">', s)
    return m.group(0) if m else ""


NAV = [
    ("grp", "总览"),
    ("item", "#overview", "overview", "00", "考试情报 · 题型与分值"),
    ("grp", "五大题型 · 逐块攻克"),
    ("item", "#writing", "writing", "01", "写作 · 议论文 15 分"),
    ("item", "#vocab", "vocab", "02", "单词和词组填空 20 分"),
    ("item", "#listening", "listening", "03", "听力 15 分"),
    ("item", "#reading", "reading", "04", "阅读 30 分"),
    ("item", "#translation", "translation", "05", "翻译 20 分"),
    ("grp", "考前"),
    ("item", "#plan", "plan", "06", "7 天冲刺 · 考场策略"),
]

CHEV = ('<span class="chev"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="m9 6 6 6-6 6"/></svg></span>')

BRAND = (
    '<span class="brand-mark is-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true">'
    '<path d="M12 6.5c-1.75-1.3-3.5-1.85-5.3-1.65a.95.95 0 0 0-.85.95v9.9c0 .62.53 1.09 1.15 1.02 1.55-.16 3.1.28 4.45 1.24.32.23.74.23 1.06 0 1.35-.96 2.9-1.4 4.45-1.24.62.07 1.15-.4 1.15-1.02 V5.8a.95.95 0 0 0-.85-.95c-1.8-.2-3.55.35-5.3 1.65z" fill="currentColor" fill-opacity=".96"/>'
    '<path d="M12 7.7v9.4" stroke="rgba(20,40,90,.45)" stroke-width="1" stroke-linecap="round"/></svg></span>'
)


def build_nav():
    out = ['<div class="nv-mod" data-mod="enfinal">',
           '<button class="nv-h" type="button" data-fold="enfinal">%s<b>英语期末复习</b><em>7</em></button>' % CHEV,
           '<div class="nv-list">']
    for row in NAV:
        if row[0] == "grp":
            out.append('<div class="nv-grp">%s</div>' % row[1])
        else:
            _, href, uid, no, tt = row
            out.append(
                '<a class="nv-i" href="%s" data-unit="%s"><span class="no">%s</span>'
                '<span class="tt">%s</span><span class="mk"></span></a>' % (href, uid, no, tt)
            )
    out.append("</div></div>")
    out.append(
        '<div class="nv-mod fold" data-mod="more">'
        '<button class="nv-h" type="button" data-fold="more">%s<b>大学英语其他页面</b><em>3</em></button>'
        '<div class="nv-list">'
        '<div class="nv-grp">配套资料</div>'
        '<a class="nv-i" href="./b1.html"><span class="no">B1</span><span class="tt">第 1 册 · 课内习题</span><span class="mk"></span></a>'
        '<a class="nv-i" href="./index.html"><span class="no">E</span><span class="tt">大学英语首页</span><span class="mk"></span></a>'
        '<a class="nv-i" href="./cet4.html"><span class="no">4</span><span class="tt">四级学习专区</span><span class="mk"></span></a>'
        "</div></div>" % CHEV
    )
    return "\n".join(out)


def build_page(title, desc, body_html):
    return """<!DOCTYPE html>
<html lang="zh-CN" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>__TITLE__</title>
<meta name="description" content="__DESC__">
<meta name="theme-color" content="#060d1a">
<meta name="color-scheme" content="dark light">
__FAV__
<script src="../js/boot.js"></script>
<link rel="stylesheet" href="../acm/assets/shell.css">
<link rel="stylesheet" href="../acm/assets/content.css">
<link rel="stylesheet" href="./ex.css">
<link rel="stylesheet" href="./math.css">
<link rel="stylesheet" href="./math-final.css">
<link rel="stylesheet" href="./en-final.css">
</head>
<body data-book="enfinal">
<div class="app">
  <aside class="side" id="side">
    <div class="side-top">
      <a class="brand" href="./index.html">
        __BRAND__
        <span class="brand-txt"><b>课程学习站</b><small>大学英语 · 期末复习</small></span>
      </a>
      <button class="side-x" id="sideX" type="button" aria-label="收起侧栏">✕</button>
    </div>
    <div class="side-search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>
      <input id="sideSearch" type="search" placeholder="搜题型、句型、词汇…" autocomplete="off" aria-label="搜索">
      <kbd>Ctrl K</kbd>
    </div>
    <nav class="side-nav" id="nav" aria-label="本页目录">
__NAV__
    </nav>
    <div class="side-foot">
      <div class="pg-t"><span>本页已学</span><b id="pgNum">0 / 7</b></div>
      <div class="pg-bar"><i id="pgBar"></i></div>
      <div class="side-tools">
        <a class="mini-btn" href="./b1.html">第 1 册</a>
        <a class="mini-btn" href="./index.html">英语首页</a>
      </div>
    </div>
  </aside>

  <div class="main">
    <header class="top" id="top">
      <button class="burger" id="burger" type="button" aria-label="打开目录">☰</button>
      <div class="crumb"><a href="./index.html">课程学习站</a><span class="sep">/</span><span class="cur">大学英语 B1 期末复习</span></div>
      <div class="top-r">
        <a class="top-btn home-btn" href="../index.html" title="回到网站主页"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10.6 12 4l8 6.6"/><path d="M6.4 9.4V19a1 1 0 0 0 1 1h3.1v-4.6h3v4.6h3.1a1 1 0 0 0 1-1V9.4"/></svg><span class="tl">返回主页</span></a>
        <button class="top-btn" id="themeBtn" type="button" title="切换深浅色"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M18.4 5.6 17 7M7 17l-1.4 1.4"/><circle cx="12" cy="12" r="3.6"/></svg><span class="tl">浅色</span></button>
        <a class="top-btn mf-toplink" href="./b1.html"><span class="tl">第 1 册</span></a>
        <a class="top-btn mf-toplink" href="./cet4.html"><span class="tl">四级专区</span></a>
      </div>
    </header>

    <button class="to-top" id="toTop" type="button" aria-label="回到顶部" title="回到顶部"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg></button>

    <div class="scroll" id="scroll">
      <div class="readbar"><i id="readBar"></i></div>
      <div class="view">
        <div class="stage">
          <article class="doc doc-study" id="doc">
__BODY__
          </article>
        </div>
        <aside class="rail" id="rail">
          <div class="rail-in">
            <div class="rail-t">本页目录</div>
            <nav id="tocList"></nav>
          </div>
        </aside>
      </div>
    </div>
  </div>
</div>
<div class="mask"></div>
<script src="./skin.js"></script>
<script src="./en.js"></script>
<script src="./en-final.js"></script>
</body>
</html>
""".replace("__TITLE__", title).replace("__DESC__", desc).replace("__FAV__", _favicon()).replace("__BRAND__", BRAND).replace("__NAV__", build_nav()).replace("__BODY__", body_html)
