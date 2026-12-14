# -*- coding: utf-8 -*-
"""
build_en_home.py — 生成 site/en/index.html（课程学习站首页）

为什么重写：旧页是「顶部横向导航 + 两栏正文」的老外壳，宽度和 acm 子站对不上。
现在统一成 acm 的全屏外壳（侧栏 + 顶栏 + 右侧目录），首页直接用 acm 首页那套组件
（.hero / .hero-stats / .sec-t / .paths / .mods / .home-foot），尺寸自然一致。

内容来源：旧页正文（tools/legacy/en-index.html）里的三步学习法、六个模块、
24 个单元矩阵与数据源说明，逐段搬过来，只换外壳与组件。

用法：python tools/build_en_home.py
"""
import io
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from nav_shared import build_nav
import re

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SITE = os.path.join(ROOT, "site", "en")
LEGACY = os.path.join(ROOT, "tools", "legacy", "en-index.html")
OUT = os.path.join(SITE, "index.html")

src = io.open(LEGACY, encoding="utf-8").read()


def squeeze(t):
    return re.sub(r"\s+", " ", t).strip()


# ----------------------------------------------------------------------
# 1. 从旧页取数据
# ----------------------------------------------------------------------
def parse_books():
    books = []
    for m in re.finditer(r'<div class="book" id="(b\d)"><div class="bn">(.*?)</div>'
                         r'<h3>(.*?)</h3><p>(.*?)</p>', src, re.S):
        bid, tag, title, desc = m.groups()
        books.append(dict(id=bid, tag=squeeze(tag), title=squeeze(title),
                          desc=squeeze(desc), units=[]))
    # 单元：按出现顺序分给对应册
    cur = -1
    for m in re.finditer(r'<div class="book" id="b\d"|<a class="uw" href="([^"]+)"><b>(.*?)</b><span>(.*?)</span></a>', src):
        if m.group(0).startswith('<div class="book'):
            cur += 1
        elif cur >= 0:
            books[cur]["units"].append(dict(href=m.group(1), en=squeeze(m.group(2)),
                                            zh=squeeze(m.group(3))))
    return books


def parse_steps():
    out = []
    for m in re.finditer(r'<div class="step"><span class="n">(\d)</span><b>(.*?)</b><span>(.*?)</span></div>', src, re.S):
        out.append((m.group(1), squeeze(m.group(2)), squeeze(m.group(3))))
    return out


def parse_modules():
    out = []
    for m in re.finditer(r'<div class="ml"><b><i>(M\d)</i>(.*?)</b><span>(.*?)</span></div>', src, re.S):
        out.append((m.group(1), squeeze(m.group(2)), squeeze(m.group(3))))
    return out


def parse_src_block():
    i = src.find('<div class="callout ok">', src.find('id="src"'))
    j = src.find("</main>", i)
    block = src[i:j]
    block = block.replace('<div class="callout warn">', '<div class="callout">')
    # 表格第一列被长 URL 挤成一字一行：加 colgroup + 专用类，交给 ex.css 控宽
    block = block.replace(
        "<table><thead><tr><th>数据源</th><th>说明</th></tr></thead><tbody>",
        '<table class="srctbl"><colgroup><col style="width:26%"><col style="width:74%"></colgroup>'
        "<thead><tr><th>数据源</th><th>说明</th></tr></thead><tbody>")
    return block.strip()


BOOKS = parse_books()

# 旧页里第 1 册 Unit 2 的课文名是「People and Relationships」，按 WE Learn 已更正为
# Understanding Relationships（见 b1.html 的「一处更正」），这里同步过去
for _b in BOOKS:
    if _b["id"] == "b1":
        for _u in _b["units"]:
            if "People and Relationships" in _u["en"]:
                _u["en"] = _u["en"].replace("People and Relationships", "Understanding Relationships")
                _u["zh"] = "理解人际关系"
STEPS = parse_steps()
MODULES = parse_modules()
SRCBLOCK = parse_src_block()

UNIT_TOTAL = sum(len(b["units"]) for b in BOOKS)

# ----------------------------------------------------------------------
# 2. 渲染片段
# ----------------------------------------------------------------------
def render_books():
    out = []
    for b in BOOKS:
        tiles = "".join(
            '<a class="ug" href="%s"><b>%s</b><span>%s</span></a>' % (u["href"], u["en"], u["zh"])
            for u in b["units"])
        out.append(
            '<div class="book" id="%s">'
            '<div class="bn">%s</div>'
            '<h3>%s</h3>'
            '<p>%s</p>'
            '<div class="ugrid">%s</div>'
            '<a class="enter" href="./%s.html">进入本册 →</a>'
            '</div>' % (b["id"], b["tag"], b["title"], b["desc"], tiles, b["id"]))
    return "".join(out)


def render_steps():
    out = []
    for n, title, desc in STEPS:
        out.append('<div class="path"><span class="pk">STEP %s</span><b>%s</b><p>%s</p></div>'
                   % (n, title, desc))
    return "".join(out)


def render_modules():
    out = []
    for tag, name, desc in MODULES:
        out.append('<a class="mod-c" href="./b1.html#u1">'
                   '<div class="mt"><b>%s</b><em>%s</em></div>'
                   '<div class="md">%s</div></a>' % (name, tag, desc))
    return "".join(out)


HEAD = """<!DOCTYPE html>
<html lang="zh-CN" data-theme="dark">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>课程学习站 · 大学英语 + 高等数学</title>
<meta name="description" content="课程学习站：高等数学（宋浩讲义 13 章 75 节）、大学英语（四册 24 单元）、四级学习专区（24 套真题）、六级学习专区（24 套真题）、工程制图（15 章 64 节），都按「节表 → 逐节知识点 → 速查 → 易错 → 例题」组织。">
<meta name="theme-color" content="#060d1a">
<meta name="color-scheme" content="dark light">
<link rel="icon" href="data:image/svg+xml,%3Csvg%20xmlns%3D%27http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%27%20viewBox%3D%270%200%2064%2064%27%3E%3Cdefs%3E%3ClinearGradient%20id%3D%27g%27%20x1%3D%270%27%20y1%3D%270%27%20x2%3D%271%27%20y2%3D%271%27%3E%3Cstop%20offset%3D%270%27%20stop-color%3D%27%232f63f6%27%2F%3E%3Cstop%20offset%3D%27.5%27%20stop-color%3D%27%237b7bff%27%2F%3E%3Cstop%20offset%3D%271%27%20stop-color%3D%27%231fc7ae%27%2F%3E%3C%2FlinearGradient%3E%3CclipPath%20id%3D%27c%27%3E%3Crect%20width%3D%2764%27%20height%3D%2764%27%20rx%3D%2715%27%2F%3E%3C%2FclipPath%3E%3C%2Fdefs%3E%3Crect%20width%3D%2764%27%20height%3D%2764%27%20rx%3D%2715%27%20fill%3D%27url%28%23g%29%27%2F%3E%3Cg%20clip-path%3D%27url%28%23c%29%27%3E%3Cpath%20d%3D%27M-8%2042%20L64%204%20L64%20-8%20L-8%2030%20Z%27%20fill%3D%27%23fff%27%20fill-opacity%3D%27.10%27%2F%3E%3C%2Fg%3E%3Crect%20x%3D%27.9%27%20y%3D%27.9%27%20width%3D%2762.2%27%20height%3D%2762.2%27%20rx%3D%2714.2%27%20fill%3D%27none%27%20stroke%3D%27%23fff%27%20stroke-opacity%3D%27.26%27%20stroke-width%3D%271.2%27%2F%3E%3Cg%20transform%3D%27translate%2832%2032%29%20scale%281.16%29%20translate%28-32%20-32%29%27%3E%3Cpath%20d%3D%27M32%2021.8c-4.4-3.2-8.8-4.3-13.2-3.9a1.4%201.4%200%200%200-1.3%201.4v25.1c0%201%20.9%201.7%201.9%201.6%203.9-.3%207.9.7%2011.4%203.1.7.5%201.7.5%202.4%200%203.5-2.4%207.5-3.4%2011.4-3.1%201%20.1%201.9-.6%201.9-1.6V19.3c0-.7-.6-1.3-1.3-1.4-4.4-.4-8.8.7-13.2%203.9z%27%20fill%3D%27%23fff%27%20fill-opacity%3D%27.97%27%2F%3E%3Cpath%20d%3D%27M32%2024.8v23.8%27%20stroke%3D%27%233d6bd6%27%20stroke-opacity%3D%27.4%27%20stroke-width%3D%271.8%27%20stroke-linecap%3D%27round%27%2F%3E%3C%2Fg%3E%3C%2Fsvg%3E">
<script src="../js/boot.js"></script>
<link rel="stylesheet" href="../acm/assets/shell.css">
<link rel="stylesheet" href="../acm/assets/content.css">
<link rel="stylesheet" href="./ex.css">
</head>
<body data-book="home">
<div class="app">
  <aside class="side" id="side">
    <div class="side-top">
      <a class="brand" href="./index.html">
        <span class="brand-mark is-mark" aria-hidden="true"><svg viewBox="0 0 24 24" fill="none" aria-hidden="true"><path d="M12 6.5c-1.75-1.3-3.5-1.85-5.3-1.65a.95.95 0 0 0-.85.95v9.9c0 .62.53 1.09 1.15 1.02 1.55-.16 3.1.28 4.45 1.24.32.23.74.23 1.06 0 1.35-.96 2.9-1.4 4.45-1.24.62.07 1.15-.4 1.15-1.02 V5.8a.95.95 0 0 0-.85-.95c-1.8-.2-3.55.35-5.3 1.65z" fill="currentColor" fill-opacity=".96"/><path d="M12 7.7v9.4" stroke="rgba(20,40,90,.45)" stroke-width="1" stroke-linecap="round"/></svg></span>
        <span class="brand-txt"><b>课程学习站</b><small>高数 · 英语 · 制图 · 单片机</small></span>
      </a>
      <button class="side-x" id="sideX" type="button" aria-label="收起侧栏">✕</button>
    </div>
    <div class="side-search">
      @@SEARCH@@
      <input id="sideSearch" type="search" placeholder="搜课程、册次、单元…" autocomplete="off" aria-label="搜索">
      <kbd>Ctrl K</kbd>
    </div>
    @@NAV@@
    <div class="side-foot">
      <div class="pg-t"><span>内容规模</span><b>13 章 · 750 题 · 24 单元</b></div>
      <div class="side-tools">
        <a class="mini-btn" href="./math.html">高等数学</a>
        <a class="mini-btn" href="./b1.html">大学英语</a>
      </div>
    </div>
  </aside>

  <div class="main">
    <header class="top" id="top">
      <button class="burger" id="burger" type="button" aria-label="打开目录">☰</button>
      <div class="crumb"><a href="../index.html">校园主页</a><span class="sep">/</span><span class="cur">课程学习站</span></div>
      <div class="top-r">
        <a class="top-btn home-btn" href="../index.html" title="回到网站主页"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"><path d="M4 10.6 12 4l8 6.6"/><path d="M6.4 9.4V19a1 1 0 0 0 1 1h3.1v-4.6h3v4.6h3.1a1 1 0 0 0 1-1V9.4"/></svg><span class="tl">返回主页</span></a>
        <button class="top-btn" id="themeBtn" type="button" title="切换深浅色">@@THEME@@<span class="tl">浅色</span></button>
        <a class="top-btn" href="./math.html"><span class="tl">高等数学</span></a>
        <a class="top-btn" href="./b1.html"><span class="tl">第 1 册</span></a>
      </div>
    </header>

    <button class="to-top" id="toTop" type="button" aria-label="回到顶部" title="回到顶部">@@TOPHAT@@</button>

    <div class="scroll" id="scroll">
      <div class="readbar"><i id="readBar"></i></div>
      <div class="view">
        <div class="stage">
          <article class="doc doc-study" id="doc">

            <header class="hero">
              <div class="eyebrow">Campus · 课程学习子站</div>
              <h1>七门课，<span>一套外壳</span></h1>
              <p>高等数学负责「把公式背到能默写、把图形看明白」；大学英语负责「按平台任务链做完整单元的题」；工程制图负责「把国标规范和画法练成条件反射」；数字电子技术负责「把门电路与时序逻辑推到底」；模拟电子技术负责「看懂一条从信号到电源的放大链路」；STM32 单片机负责「让代码真的驱动硬件」——标准库 19 课讲寄存器与库函数，HAL 24 课讲 CubeMX 与图形化配置；另有电子与单片机资料库 12 套完整教程。计算与人工智能基础负责「把大模型到 AI 开发的七个模块过成一张知识点清单」——M1–M7，46 个知识点、60 学时。七门课共用一套目录、一套检索、一套外观，换课不用重新找路。</p>
              <div class="hero-stats">
                <div><b>7</b><span>门课</span></div>
                <div><b>13</b><span>高数章</span></div>
                <div><b>@@UNITS@@</b><span>英语单元</span></div>
                <div><b>9</b><span>制图章</span></div>
                <div><b>9</b><span>数电章</span></div>
                <div><b>10</b><span>模电章</span></div>
                <div><b>43</b><span>单片机课</span></div>
              </div>
            </header>

            <div class="sec-t"><h2 id="entry">从哪进</h2><em>七门课，十三个入口</em></div>
            <div class="paths">
              <a class="path" href="./math.html">
                <span class="pk">高等数学 · 13 章 75 节</span>
                <b>15 分钟速览 + 逐节讲解 + 例题</b>
                <p>上册 7 章、下册 6 章，节次与页码照《宋浩高等数学讲义》。每章开头一张 <b>15 分钟速览</b>（必背三条 / 高频失分 / 配套视频）→ 章首图解 → 节表（必会 / 怎么考）→ <b>逐节讲解</b>（每节 900–1600 字）→ 核心公式 → 易错点 → <b>4 道章末例题</b>与节末练习（答案可折叠）。全站 52 道例题、27 讲 B 站视频已对应到章；另有<b>公式总表</b>（8 组 40 张表 248 条，支持即时搜索，独立一页）。</p>
                <span class="go">打开高等数学 →</span>
              </a>
              <a class="path" href="./math750.html">
                <span class="pk">高等数学 · 750 题</span>
                <b>上、下册 · 按章 13 页 · 逐题解析</b>
                <p>宋浩《精选 750 题》题目册 + 答案册对照整理，按章拆页：上册 7 页（函数与极限～微分方程）、下册 6 页（向量与空间解析几何、多元函数微分、重积分、曲线积分、曲面积分、无穷级数），共 13 章 1500 题。每题可点开「答案与解析」，题号能标记「做过了」；公式在构建期排好，不闪。</p>
                <span class="go">开始刷题 →</span>
              </a>
              <a class="path" href="./b1.html">
                <span class="pk">大学英语 · 第 1 册</span>
                <b>课内习题对齐版</b>
                <p>六个单元的课内习题按 WE Learn 真实任务链重排，Translation 六组题面与参考译文按教材录入，配逐句结构对照与逐题解析。</p>
                <span class="go">打开第 1 册 →</span>
              </a>
              <a class="path" href="./cet4.html">
                <span class="pk">四级学习专区 · 24 套真题</span>
                <b>写作 + 翻译题库 · 分值表 · 30 天计划</b>
                <p>2023.03–2026.06 八次考试 24 套原卷，每套可打开整卷页：听力 25 题选项、阅读三节原文与题目、写作题干、翻译原文，附解析册的答案与逐题讲解；另配题型分值与 30 天计划。</p>
                <span class="go">进入四级专区 →</span>
              </a>
              <a class="path" href="./cet6.html">
                <span class="pk">六级学习专区 · 24 套真题</span>
                <b>整卷题目 + 解析 · 引语写作</b>
                <p>2023.03–2026.06 八次考试 24 套原卷，每套仍是整卷页：听力 25 题、阅读三节、写作（150–200 词，要求抄首句）、翻译（180–200 字），附解析册的答案与讲解。</p>
                <span class="go">进入六级专区 →</span>
              </a>
              <a class="path" href="./de.html">
                <span class="pk">数字电子技术 · 9 章 30 节</span>
                <b>数制 → 逻辑代数 → 组合 → 时序</b>
                <p>按期末考的顺序排：数制与码制、逻辑代数与卡诺图、门电路、组合逻辑、锁存器与触发器、时序逻辑与计数器、存储器、555 定时器、AD/DA。每章带公式、例题（答案折叠）与易错点，末尾有公式速查表。</p>
                <span class="go">打开数电 →</span>
              </a>
              <a class="path" href="./ae.html">
                <span class="pk">模拟电子技术 · 10 章 34 节</span>
                <b>器件 → 放大 → 反馈 → 电源</b>
                <p>按教材顺序：二极管与晶体管、基本放大、差分与多级、集成运放、频率响应、反馈、运算与处理、波形产生、功率放大、直流电源。每章带公式、例题（解析默认遮住）与易错点，末尾有公式速查表。</p>
                <span class="go">打开模电 →</span>
              </a>
              <a class="path" href="./stm32.html">
                <span class="pk">STM32 单片机 · 19 课</span>
                <b>标准库 · 从点灯到总线</b>
                <p>六篇 19 课按「篇—课」推进：GPIO 输出/输入 → OLED → EXTI → 定时中断 / PWM / 输入捕获 / 编码器 → ADC → DMA → USART / I2C+MPU6050 / SPI+W25Q64 → RTC / PWR / 看门狗 / 内部 FLASH。每课固定四件：<b>要解决什么问题</b>、<b>原理与寄图层</b>、<b>能直接编译的标准库代码</b>、<b>四道带解析的练习</b>，另附库函数与报错速查表。</p>
                <span class="go">打开 STM32 课程 →</span>
              </a>
              <a class="path" href="./stm32-hal.html">
                <span class="pk">STM32 HAL 库 · 24 课</span>
                <b>CubeMX · 从图形化配置到外设</b>
                <p>同一块 F103C8T6 的第二种写法：CubeMX 点引脚 / 时钟 / 外设 → 生成 HAL 工程 → 只在 USER CODE 区写业务。24 课六篇：HAL 框架与 CubeMX → GPIO / EXTI / NVIC → USART → 看门狗 / 定时器 / PWM / 捕获 / 高级定时器 → I2C / SPI / DMA / ADC → RTC / 低功耗 / CAN / 提高篇。每课给 CubeMX 配置表、可编译的 HAL 代码、坑与四道练习，附录附 199 讲视频对照与 HAL API 速查。</p>
                <span class="go">打开 HAL 课程 →</span>
              </a>

              <a class="path" href="./electronics.html">
                <span class="pk">电子与单片机资料库 · 12 套</span>
                <b>电路 · 数电 · 51 · STM32 · HAL · 微机</b>
                <p>从整站离线包里完整收进 12 套电子与单片机教程：邱关源《电路》12 章、数字电子技术、时序逻辑、51 单片机 35 章、51 汇编、51 前置、微机原理 12 篇、STM32 深度版 22 章 / 江协版 15 章 49 节、TIM 定时器 13 节、蓝桥杯 G431、F103C8T6 HAL 14 章，共 23 个页面。保留原教程的章节分页、搜索、深色模式与学习进度，与本站 STM32 标准库/HAL 两门短课互为补充。</p>
                <span class="go">打开资料库 →</span>
              </a>

              <a class="path" href="./draw.html">
                <span class="pk">工程制图 · 15 章 64 节</span>
                <b>按课件章节推进</b>
                <p>制图基本知识 → 正投影 → 立体投影 → 轴测图 → 组合体 → 表达方法 → 标准件 → 零件图 → 装配图；字幕专题再补相对位置、换面法、截交线、相贯线、尺寸标注与 CAD 入门。每章给规范速查、易错点与例题。</p>
                <span class="go">打开工程制图 →</span>
              </a>
              <a class="path" href="./ai.html">
                <span class="pk">计算与人工智能基础 · 7 模块 46 知识点</span>
                <b>按课程大纲 M1–M7 逐条整理</b>
                <p>大模型基础与提示工程 → 计算思维与计算基础 → Python 与数据处理 → 机器学习与神经网络 → 大模型应用与 AI 开发 → 安全与伦理 → 未来工程师挑战，共 60 学时。每条知识点只写「是什么」与「要掌握」，模块末尾附最常踩的坑；可按模块翻，也可直接搜概念。</p>
                <span class="go">打开 AI 导论 →</span>
              </a>
              <a class="path" href="#books">
                <span class="pk">大学英语 · 四册</span>
                <b>24 个单元全览</b>
                <p>每册 6 个单元、每单元固定 6 个模块（M1–M6）。这里能看到四册的单元名与话题，点进去直接落在对应单元。</p>
                <span class="go">看四册清单 →</span>
              </a>
            </div>

            <div class="sec-t"><h2 id="how">三步学习法</h2><em>一个英语单元分三次、每次半小时</em></div>
            <div class="paths">@@STEPS@@</div>
            <div class="callout"><p><b>一句话原则：</b>单元里的 6 个模块是「清单」，不是「课文」。哪一项薄弱就点哪一项，不用按顺序。M6 的自测清单如果四条都打不上勾，说明前面三个模块白看了，回头补。</p></div>

            <div class="sec-t"><h2 id="modules">每个单元里的 6 个学习模块</h2><em>四册 24 个单元结构完全一致</em></div>
            <div class="mods">@@MODULES@@</div>
            <div class="callout ok">
              <p><b>模块下面还挂着一层「课内例题精讲」</b> —— 教材里每一道课内练习（Use of Language 的选词填空 / 短语填空 / 句型转换、WE Learn Task、段落翻译、写作规划）都配了<b>逐题答案与解析</b>，解析里写清考的语法点、固定搭配，以及容易混的近义词辨析。</p>
              <p>每组例题右上角有<b>「遮住解析自测」</b>：先点它把解析盖住，做完再显示对答案 —— 这比直接读解析有用得多。</p>
              <p>标记说明：<span class="exk off">教材原题</span> = 题目来自教材或课内练习，逐字录入；<span class="exk self">自编</span> = 该单元的原题还没拿到，先按同样的题型与考点自编一套顶上。</p>
            </div>

            <div class="sec-t"><h2 id="books">四册 · @@UNITS@@ 个单元</h2><em>点单元直接落到对应册页的锚点</em></div>
            <div class="books">@@BOOKS@@</div>

            <div class="sec-t"><h2 id="src">这些内容从哪来</h2><em>哪些是官方口径，哪些是按话题补的</em></div>
            @@SRCBLOCK@@

            <div class="home-foot">
              <span>© 2026 校园主页 · 课程学习站 · 纯静态页面，不收集任何数据</span>
              <span>高等数学：宋浩讲义上下册 · 大学英语：领航大学英语四册 · 工程制图：320 页课件 + 字幕专题</span>
              <span>教材课文原文与官方练习不在站内（版权归外教社），请配合纸质教材与 WE Learn 平台使用。</span>
            </div>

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
</body>
</html>
"""

CHEV = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
        'stroke-linecap="round" stroke-linejoin="round"><path d="m9 6 6 6-6 6"/></svg>')
SEARCH = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
          'stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.6-3.6"/></svg>')
THEME = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" '
         'stroke-linecap="round" stroke-linejoin="round">'
         '<path d="M12 3v2M12 19v2M3 12h2M19 12h2M5.6 5.6 7 7M17 17l1.4 1.4M18.4 5.6 17 7M7 17l-1.4 1.4"/>'
         '<circle cx="12" cy="12" r="3.6"/></svg>')
TOPHAT = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M12 19V5M6 11l6-6 6 6"/></svg>')

MATH_CH = [(1, "函数与极限"), (2, "导数与微分"), (3, "中值定理与导数应用"),
           (4, "不定积分"), (5, "定积分"), (6, "定积分的应用"), (7, "微分方程"),
           (8, "向量代数与空间解析几何"), (9, "多元函数微分法"),
           (10, "重积分"), (11, "曲线积分"), (12, "曲面积分"), (13, "无穷级数")]


def math_nav(items):
    return "".join('<a class="nv-i" href="./math.html#m%d"><span class="no">%02d</span>'
                   '<span class="tt">%s</span></a>' % (n, n, t) for n, t in items)


def main():
    page = (HEAD.replace("@@NAV@@", build_nav("./b1.html", "math"))
                .replace("@@SEARCH@@", SEARCH)
                .replace("@@CHEV@@", CHEV)
                .replace("@@THEME@@", THEME)
                .replace("@@TOPHAT@@", TOPHAT)
                .replace("@@MATHUP@@", math_nav(MATH_CH[:7]))
                .replace("@@MATHDN@@", math_nav(MATH_CH[7:]))
                .replace("@@STEPS@@", render_steps())
                .replace("@@MODULES@@", render_modules())
                .replace("@@BOOKS@@", render_books())
                .replace("@@SRCBLOCK@@", SRCBLOCK)
                .replace("@@UNITS@@", str(UNIT_TOTAL)))
    io.open(OUT, "w", encoding="utf-8", newline="\n").write(page)
    print("books:", [(b["id"], len(b["units"])) for b in BOOKS])
    print("steps:", len(STEPS), "modules:", len(MODULES))
    print("written:", OUT, len(page), "chars")


if __name__ == "__main__":
    main()
