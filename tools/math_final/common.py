# -*- coding: utf-8 -*-
"""高数 B1 期末复习页的公共积木：公式片段、知识条、例题卡、答题卡、页面外壳。"""
import os
import re

# tools/math_final/common.py → 仓库根目录是上三级
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SITE = os.path.join(ROOT, "site")
EN = os.path.join(SITE, "en")


# ------------------------------------------------------------------ 公式片段
def lm(sub, base="lim"):
    return '<span class="lm">%s<span class="s">%s</span></span>' % (base, sub)


def fr(n, d):
    return '<span class="fr"><span class="n">%s</span><span class="d">%s</span></span>' % (n, d)


def fm(x):
    return '<span class="fm">%s</span>' % x


def fml(*rows):
    return '<div class="fml">' + "".join('<span class="row">%s</span>' % r for r in rows) + "</div>"


# ------------------------------------------------------------------ 结构积木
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


def sect_table(rows):
    """rows: (节链接 html, 必须会, 期末怎么考)"""
    body = "".join(
        "<tr><td>%s</td><td>%s</td><td>%s</td></tr>" % r for r in rows
    )
    return (
        '<table class="sectbl"><colgroup><col style="width:26%%"><col style="width:39%%"><col style="width:35%%"></colgroup>'
        "<thead><tr><th>节</th><th>必须会</th><th>期末怎么考</th></tr></thead>"
        "<tbody>%s</tbody></table>" % body
    )


def kpt(sid, items):
    lis = []
    for i, (title, desc) in enumerate(items, 1):
        lis.append('<li id="%s-p%d"><b>%s</b>\n<span class="kd">%s</span></li>' % (sid, i, title, desc))
    return '<ol class="kpt">\n' + "\n".join(lis) + "\n</ol>"


def pit(items):
    return '<ul class="pit">\n' + "\n".join("<li>%s</li>" % x for x in items) + "\n</ul>"


def eg(n, q, s, t, lv=""):
    lvt = '<span class="eg-lv">%s</span>' % lv if lv else ""
    return (
        '<div class="eg">\n'
        '<div class="eg-h"><span class="eg-n">例 %d</span>%s<b>题目</b>'
        '<button class="chip act" type="button" data-veil>遮住解答</button></div>\n'
        '<p class="eg-q">%s</p>\n'
        '<div class="eg-s"><b>解　</b>%s</div>\n'
        '<p class="eg-t">%s</p>\n'
        "</div>" % (n, lvt, q, s, t)
    )


def exset(items, sid=""):
    out = ['<div class="exset"%s>' % (' data-ex="%s"' % sid if sid else "")]
    for i, (q, a, t) in enumerate(items, 1):
        out.append(
            '<div class="ex">\n'
            '<div class="ex-h"><span class="ex-n">练 %d</span>先自己做，再展开答案</div>\n'
            '<p class="ex-q">%s</p>\n'
            '<details class="ex-a"><summary>展开答案与解析</summary>\n'
            '<div class="ex-a-body"><p><b>解　</b>%s</p>\n<p class="ex-t">%s</p></div>\n'
            "</details>\n</div>" % (i, q, a, t)
        )
    out.append("</div>")
    return "\n".join(out)


def bullets(items, cls=""):
    return '<ul%s>%s</ul>' % (' class="%s"' % cls if cls else "", "".join("<li>%s</li>" % x for x in items))


# ------------------------------------------------------------------ 答题卡
def qz_auto(qid, no, score, chapter, stem, opts, ans, exp, cols=False, kind="单选"):
    ob = "".join(
        '<button class="opt" type="button" data-k="%s">%s</button>' % (k, label) for k, label in opts
    )
    return (
        '<div class="qz" id="%s" data-qid="%s" data-kind="auto" data-score="%d" data-ans="%s">\n'
        '<div class="qz-h"><span class="qz-n">%s</span><span class="qz-tag sc">%d 分</span>'
        '<span class="qz-tag">%s</span><span class="qz-tag">%s</span></div>\n'
        '<div class="qz-b">%s</div>\n'
        '<div class="qz-opts%s">%s</div>\n'
        '<div class="qz-a">%s</div>\n'
        "</div>"
        % (
            qid, qid, score, ans, no, score, kind, chapter, stem,
            " col" if cols else "", ob, exp,
        )
    )


def qz_subj(qid, no, score, chapter, stem, ans, tip="", kind="填空", show="查看参考答案"):
    tipt = '<p>%s</p>' % tip if tip else ""
    return (
        '<div class="qz" id="%s" data-qid="%s" data-kind="subj" data-score="%d">\n'
        '<div class="qz-h"><span class="qz-n">%s</span><span class="qz-tag sc">%d 分</span>'
        '<span class="qz-tag">%s</span><span class="qz-tag">%s</span></div>\n'
        '<div class="qz-b">%s</div>\n'
        '<div class="qz-btns"><button class="qz-btn" type="button" data-qz-show>%s</button></div>\n'
        '<div class="qz-a"><span class="ans">参考答案</span>%s%s\n'
        '<div class="qz-self"><span>对照后自评：</span>'
        '<button type="button" data-g="1">做对了 +%d</button>'
        '<button type="button" data-g="0">做错了</button></div></div>\n'
        "</div>"
        % (qid, qid, score, no, score, kind, chapter, stem, show, ans, tipt, score)
    )



def qz_free(qid, no, chapter, stem, ans, tip="", kind="简答"):
    """不计分的主观题卡（小测卷）：展开参考答案 + 对/错自评。"""
    tipt = '<p>%s</p>' % tip if tip else ""
    return (
        '<div class="qz" id="%s" data-qid="%s" data-kind="subj" data-score="0">\n'
        '<div class="qz-h"><span class="qz-n">%s</span><span class="qz-tag">%s</span><span class="qz-tag">%s</span></div>\n'
        '<div class="qz-b">%s</div>\n'
        '<div class="qz-btns"><button class="qz-btn" type="button" data-qz-show>查看参考答案</button></div>\n'
        '<div class="qz-a"><span class="ans">参考答案</span>%s%s\n'
        '<div class="qz-self"><span>对照后自评：</span>'
        '<button type="button" data-g="1">做对了</button>'
        '<button type="button" data-g="0">做错了</button></div></div>\n'
        "</div>"
        % (qid, qid, no, chapter, kind, stem, ans, tipt)
    )


# ------------------------------------------------------------------ 速查表
def memo_table(rows):
    """rows: (左列/考点, 右列/公式与说明)"""
    trs = []
    for k, v in rows:
        trs.append('<tr data-mf="1"><td class="k">%s</td><td class="v">%s</td></tr>' % (k, v))
    return (
        '<table class="memo"><colgroup><col style="width:34%"><col style="width:66%"></colgroup>'
        "<thead><tr><th>考点</th><th>公式 / 结论</th></tr></thead><tbody>"
        + "".join(trs)
        + "</tbody></table>"
    )


def fxgrp(gid, title, note, inner):
    return (
        '<div class="fxgrp" id="%s">\n<h4>%s<em>%s</em></h4>\n%s\n</div>'
        % (gid, title, note, inner)
    )



def qk_block(uid, keys, fails, points, time, col3="期末怎么考"):
    """15 分钟速览：必背三条 / 高频失分 / 期末怎么考。"""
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
        '<div class="qk-c"><b>高频失分</b>%s<p class="qk-time">建议学时　%s</p></div>\n'
        '<div class="qk-c"><b>%s</b><ul class="qk-v">%s</ul></div>\n'
        "</div>\n</div>" % (uid, k, f, time, col3, p)
    )


# ------------------------------------------------------------------ 页面外壳
def _favicon():
    s = open(os.path.join(EN, "math-formula.html"), encoding="utf-8").read()
    m = re.search(r'<link rel="icon" href="[^"]*">', s)
    return m.group(0) if m else ""


NAV = [
    ("grp", "总览"),
    ("item", "#overview", "overview", "00", "考试情报 · 范围与分值"),
    ("grp", "五章 · 按大纲逐节"),
    ("item", "#ch1", "ch1", "01", "函数与极限"),
    ("item", "#ch2", "ch2", "02", "导数与微分"),
    ("item", "#ch3", "ch3", "03", "中值定理与导数应用"),
    ("item", "#ch4", "ch4", "04", "不定积分"),
    ("item", "#ch5", "ch5", "05", "定积分"),
    ("grp", "冲刺工具"),
    ("item", "#formulas", "formulas", "F", "必背速查 · 可遮住自测"),
    ("item", "#drill", "drill", "D", "真题演练 · 期中 + 小测"),
    ("item", "#plan", "plan", "P", "7 天冲刺计划 · 打卡"),
]

CHEV = ('<span class="chev"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="m9 6 6 6-6 6"/></svg></span>')

BRAND = (
    '<span class="brand-mark is-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true">'
    '<path d="M12 6.5c-1.75-1.3-3.5-1.85-5.3-1.65a.95.95 0 0 0-.85.95v9.9c0 .62.53 1.09 1.15 1.02 1.55-.16 3.1.28 4.45 1.24.32.23.74.23 1.06 0 1.35-.96 2.9-1.4 4.45-1.24.62.07 1.15-.4 1.15-1.02 V5.8a.95.95 0 0 0-.85-.95c-1.8-.2-3.55.35-5.3 1.65z" fill="currentColor" fill-opacity=".96"/>'
    '<path d="M12 7.7v9.4" stroke="rgba(20,40,90,.45)" stroke-width="1" stroke-linecap="round"/></svg></span>'
)


def build_nav():
    out = ['<div class="nv-mod" data-mod="final">',
           '<button class="nv-h" type="button" data-fold="final">%s<b>高数 B1 期末</b><em>9</em></button>' % CHEV,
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
        '<button class="nv-h" type="button" data-fold="more">%s<b>高数其他页面</b><em>3</em></button>'
        '<div class="nv-list">'
        '<div class="nv-grp">配套资料</div>'
        '<a class="nv-i" href="./math.html"><span class="no">M</span><span class="tt">高数讲解 · 13 章</span><span class="mk"></span></a>'
        '<a class="nv-i" href="./math-formula.html"><span class="no">F</span><span class="tt">公式总表 · 248 条</span><span class="mk"></span></a>'
        '<a class="nv-i" href="./math750.html"><span class="no">7</span><span class="tt">750 题 · 分章练习</span><span class="mk"></span></a>'
        "</div></div>" % CHEV
    )
    return "\n".join(out)


def build_page(title, desc, body_html, scripts):
    fav = _favicon()
    nav = build_nav()
    return """<!DOCTYPE html>
<html lang="zh-CN" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title>
<meta name="description" content="%(desc)s">
<meta name="theme-color" content="#060d1a">
<meta name="color-scheme" content="dark light">
%(fav)s
<script src="../js/boot.js"></script>
<link rel="stylesheet" href="../acm/assets/shell.css">
<link rel="stylesheet" href="../acm/assets/content.css">
<link rel="stylesheet" href="./ex.css">
<link rel="stylesheet" href="./math.css">
<link rel="stylesheet" href="./math-final.css">
</head>
<body data-book="mathfinal">
<div class="app">
  <aside class="side" id="side">
    <div class="side-top">
      <a class="brand" href="./index.html">
        %(brand)s
        <span class="brand-txt"><b>课程学习站</b><small>高等数学 · 期末复习</small></span>
      </a>
      <button class="side-x" id="sideX" type="button" aria-label="收起侧栏">✕</button>
    </div>
    <div class="side-search">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>
      <input id="sideSearch" type="search" placeholder="搜章节、公式、易错点…" autocomplete="off" aria-label="搜索">
      <kbd>Ctrl K</kbd>
    </div>
    <nav class="side-nav" id="nav" aria-label="本页目录">
%(nav)s
    </nav>
    <div class="side-foot">
      <div class="pg-t"><span>本页已学</span><b id="pgNum">0 / 9</b></div>
      <div class="pg-bar"><i id="pgBar"></i></div>
      <div class="side-tools">
        <a class="mini-btn" href="./math.html">高数讲解</a>
        <a class="mini-btn" href="./math-formula.html">公式总表</a>
      </div>
    </div>
  </aside>

  <div class="main">
    <header class="top" id="top">
      <button class="burger" id="burger" type="button" aria-label="打开目录">☰</button>
      <div class="crumb"><a href="./index.html">课程学习站</a><span class="sep">/</span><span class="cur">高数 B1 期末复习</span></div>
      <div class="top-r">
        <a class="top-btn home-btn" href="../index.html" title="回到网站主页"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10.6 12 4l8 6.6"/><path d="M6.4 9.4V19a1 1 0 0 0 1 1h3.1v-4.6h3v4.6h3.1a1 1 0 0 0 1-1V9.4"/></svg><span class="tl">返回主页</span></a>
        <button class="top-btn" id="themeBtn" type="button" title="切换深浅色"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M18.4 5.6 17 7M7 17l-1.4 1.4"/><circle cx="12" cy="12" r="3.6"/></svg><span class="tl">浅色</span></button>
        <a class="top-btn mf-toplink" href="./math.html"><span class="tl">高数讲解</span></a>
        <a class="top-btn mf-toplink" href="./math-formula.html"><span class="tl">公式总表</span></a>
        <a class="top-btn mf-toplink" href="./math750.html"><span class="tl">750 题</span></a>
      </div>
    </header>

    <button class="to-top" id="toTop" type="button" aria-label="回到顶部" title="回到顶部"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg></button>

    <div class="scroll" id="scroll">
      <div class="readbar"><i id="readBar"></i></div>
      <div class="view">
        <div class="stage">
          <article class="doc doc-study" id="doc">
%(body)s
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
%(scripts)s
</body>
</html>
""" % {
        "title": title,
        "desc": desc,
        "fav": fav,
        "brand": BRAND,
        "nav": nav,
        "body": body_html,
        "scripts": scripts,
    }
