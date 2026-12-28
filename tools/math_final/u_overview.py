# -*- coding: utf-8 -*-
"""总览：考试情报、范围、期中卷分析与三轮复习路线。"""
from common import mod, unit_head, sect_table, fml, pit, bullets, fm, fr, lm


def svg_map():
    def box(x, y, no, title, sub, cls=""):
        return (
            '<rect class="cm-box %s" x="%d" y="%d" width="196" height="74" rx="11"/>'
            '<text class="cm-no %s" x="%d" y="%d">%s</text>'
            '<text class="cm-t" x="%d" y="%d">%s</text>'
            '<text class="cm-s" x="%d" y="%d">%s</text>'
            % (cls, x, y, cls, x + 14, y + 21, no, x + 14, y + 44, title, x + 14, y + 63, sub)
        )

    s = [
        '<figure class="mf-map">',
        '<svg viewBox="0 0 760 336" role="img" aria-label="高数 B1 五章关系图：函数与极限到导数与微分、中值定理与应用，导数逆运算得到不定积分与定积分；下半区两章期中未考">',
        "<defs>",
        '<marker id="mfArrow" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0.6 L7.4,4 L0,7.4" fill="none" stroke="var(--ink-4)" stroke-width="1.4"/></marker>',
        '<marker id="mfArrowHot" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0.6 L7.4,4 L0,7.4" fill="none" stroke="var(--accent)" stroke-width="1.4"/></marker>',
        '<marker id="mfArrowNew" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0.6 L7.4,4 L0,7.4" fill="none" stroke="var(--teal)" stroke-width="1.4"/></marker>',
        "</defs>",
        '<rect class="cm-zone" x="8" y="8" width="744" height="152" rx="13"/>',
        '<text class="cm-lb" x="22" y="28">期中已考 · 第 1–3 章（卷面 100 分）</text>',
        '<rect class="cm-zone" x="8" y="176" width="744" height="152" rx="13"/>',
        '<text class="cm-lb new" x="738" y="196" text-anchor="end">期中之后才学 · 只在期末考（第 4–5 章）</text>',
        # 第一行
        box(24, 48, "01", "函数与极限", "极限定义 · 计算 · 连续", "hot"),
        box(282, 48, "02", "导数与微分", "定义 · 求导 · 高阶 · 微分", "hot"),
        box(540, 48, "03", "中值定理与导数应用", "洛必达 · 单调 · 凹凸 · 极值", "hot"),
        '<path class="cm-ar hot" d="M220 85 H276"/>',
        '<text class="cm-lb hot" x="248" y="77" text-anchor="middle">极限</text>',
        '<text class="cm-lb hot" x="248" y="100" text-anchor="middle">增量比</text>',
        '<path class="cm-ar hot" d="M478 85 H534"/>',
        '<text class="cm-lb hot" x="506" y="77" text-anchor="middle">用导数</text>',
        '<text class="cm-lb hot" x="506" y="100" text-anchor="middle">研究函数</text>',
        # 第二行
        box(282, 212, "04", "不定积分", "原函数 · 换元 · 分部", "new"),
        box(540, 212, "05", "定积分", "N-L 公式 · 变上限 · 换元换限", "new"),
        '<path class="cm-ar new" d="M380 122 V206"/>',
        '<text class="cm-lb new" x="388" y="158">逆运算：已知导数</text>',
        '<text class="cm-lb new" x="388" y="174">求原函数</text>',
        '<path class="cm-ar new" d="M478 249 H534"/>',
        '<text class="cm-lb new" x="506" y="241" text-anchor="middle">N-L 公式</text>',
        '<text class="cm-lb new" x="506" y="264" text-anchor="middle">（原函数代端点）</text>',
        # 定积分定义回到极限（沿底部绕回第 1 章）
        '<path class="cm-ar hot" d="M638 286 V316 H122 V128" stroke-dasharray="6 4"/>',
        '<text class="cm-lb hot" x="380" y="310" text-anchor="middle">定积分的定义 = 和式极限 → 回到第 1 章</text>',
        "</svg>",
        "<figcaption>上半区是期中卷面已经考过的三章：第 1 章 36 分、第 2 章 32 分、第 3 章 32 分；"
        "下半区两章期中没考，只在期末出现，是这次复习真正的增量。箭头上的字是逻辑关系——"
        "导数由极限定义，中值定理用导数研究整段函数，不定积分是导数的逆运算，定积分靠 N-L 公式接回原函数，"
        "而定积分自己的定义又回到了和式极限。把这张图理顺，公式就不再是散的。</figcaption>",
        "</figure>",
    ]
    return "".join(s)


def kpis():
    items = [
        ("课程档案", "高等数学 B1 <em>IB00046</em>", "4 学分 · 72 学时 · 人工智能学院开课 · 2026 级微电子/机械/新能源/药学等专业 · 教材：同济《高等数学（第八版）》2023"),
        ("期末占比", "总评的 <em>60%</em>", "总评 = 平时 20% + 随堂检测 5% + 期中 15% + 期末 60%；期末是占比最大、也最能拉开差距的一项"),
        ("期末范围", "第 1–5 章 · <em>24 节</em>", "第 1 章 9 节、第 2 章 5 节、第 3 章 4 节、第 4 章 3 节、第 5 章 3 节（按教学大纲列出的节次）"),
        ("期中卷面结构", "100 分 · <em>4 种题型</em>", "判断 8 分（4×2）+ 单选 16 分（4×4）+ 填空 20 分（5×4）+ 计算与证明 56 分；客观 44 分、主观 56 分"),
    ]
    return '<div class="mf-kpis">' + "".join(
        '<div class="mf-kpi"><div class="k">%s</div><div class="v">%s</div><div class="d">%s</div></div>' % it
        for it in items
    ) + "</div>"


def bars():
    rows = [
        ("第 1 章 函数与极限", 36, "36 分"),
        ("第 2 章 导数与微分", 32, "32 分"),
        ("第 3 章 中值定理与应用", 32, "32 分"),
        ("第 4 章 不定积分", 0, "期中未考"),
        ("第 5 章 定积分", 0, "期中未考"),
    ]
    out = ['<div class="mf-bars">']
    for name, v, txt in rows:
        bar = '<i style="width:%d%%"></i>' % v if v else '<i class="z" style="width:100%"></i>'
        out.append('<div class="mf-bar"><b>%s</b><span class="tr">%s</span><span class="val">%s</span></div>' % (name, bar, txt))
    out.append("</div>")
    return "".join(out)


MAP_ROWS = [
    ("判 1", "有界数列一定收敛", "1.2 收敛数列的有界性", "第 1 章", 2, "#ch1-s2", "mid-t1"),
    ("判 2", "连续 ⇒ 可导", "2.1 可导与连续的关系", "第 2 章", 2, "#ch2-s1", "mid-t2"),
    ("判 3", "收敛 − 发散必发散", "1.2 收敛数列的运算性质", "第 1 章", 2, "#ch1-s2", "mid-t3"),
    ("判 4", "f′(x₀)=0 ⇒ 极值点", "3.5 极值的必要条件（反例 x³）", "第 3 章", 2, "#ch3-s5", "mid-t4"),
    ("选 1", "与 x² 等价的无穷小", "1.7 常用等价无穷小", "第 1 章", 4, "#ch1-s7", "mid-o1"),
    ("选 2", "可导/连续、有界/收敛", "1.2 + 2.1 两个关系", "第 1 / 2 章", 4, "#ch2-s1", "mid-o2"),
    ("选 3", "分段函数在 x=0 的可导性", "2.1 左右导数与可导判定", "第 2 章", 4, "#ch2-s1", "mid-o3"),
    ("选 4", "y = ln(1 + sin x²) 求导", "2.2 复合函数链式法则", "第 2 章", 4, "#ch2-s2", "mid-o4"),
    ("填 1", "(x²−1)/(x−1) 在 x=1 的间断点", "1.8 可去间断点", "第 1 章", 4, "#ch1-s8", "mid-f1"),
    ("填 2", "x³ sin(1/x) / (1 − cos x) 的极限", "1.4 无穷小 × 有界量", "第 1 章", 4, "#ch1-s4", "mid-f2"),
    ("填 3", "(tan x − x) / (x ln(1+x²)) 的极限", "1.7 等价无穷小（tan x − x ~ x³/3）", "第 1 章", 4, "#ch1-s7", "mid-f3"),
    ("填 4", "y = (2 + cos x)^x 求 dy", "2.4 幂指函数 + 2.5 微分", "第 2 章", 4, "#ch2-s4", "mid-f4"),
    ("填 5", "x² + xy + y² = 3 求 y′", "2.4 隐函数求导", "第 2 章", 4, "#ch2-s4", "mid-f5"),
    ("计 1", "参数方程 x = t − sin t, y = 1 − cos t", "2.4 参数方程一阶、二阶导", "第 2 章", 10, "#ch2-s4", "mid-c1"),
    ("计 2", "f∈C[0,1] 可导，f(0)=0, f(1)=1，证 f′(ξ)+f′(η)=2", "3.1 拉格朗日中值定理（分两段）", "第 3 章", 10, "#ch3-s1", "mid-c2"),
    ("计 3", "两个极限：(1+x²)^{sin x} 与 (e^{2x}−2e^x+1)/(√(1+x²)−1)", "1.6–1.7 1<sup>∞</sup> 型、等价无穷小", "第 1 章", 16, "#ch1-s6", "mid-c3"),
    ("计 4", "f(x)=2x³−3x²−12x+5 的单调、极值、凹凸、拐点", "3.4–3.5 列表判号与拐点", "第 3 章", 20, "#ch3-s4", "mid-c4"),
]


def map_table():
    trs = []
    for no, what, kp, ch, sc, href, qid in MAP_ROWS:
        trs.append(
            '<tr><td><a class="qref" href="#%s">%s</a></td><td>%s</td><td>%s</td><td>%s</td><td><b>%d</b></td><td><a href="%s">回看考点 →</a></td></tr>'
            % (qid, no.replace(" ", "&nbsp;"), what, kp, ch, sc, href)
        )
    return (
        '<table class="sectbl"><colgroup><col style="width:8%%"><col style="width:35%%"><col style="width:24%%"><col style="width:10%%"><col style="width:7%%"><col style="width:16%%"></colgroup>'
        "<thead><tr><th>题号</th><th>这道题考什么</th><th>对应考点</th><th>章节</th><th>分值</th><th>回看</th></tr></thead>"
        "<tbody>%s</tbody></table>" % "".join(trs)
    )


def steps():
    items = [
        ("第一轮 · 回炉", "D-7 ～ D-4", "把 24 节的考点过一遍，公式能默写",
         ["每章先读「15 分钟速览」和节表，知道这一章考什么、不考什么",
          "逐节看 kpt：每条的加粗标题能自己讲出来，再往下读解释",
          "把例题的解答遮住，先动笔，再对照；卡住的回 kpt 找依据",
          "章末自测是「会了没有」的检查，不是刷量"]),
        ("第二轮 · 题型", "D-3 ～ D-2", "每个题型固定成一套步骤，错的能说出错在哪",
         ["限时 100 分钟做一遍「期中真题」，对照考点表把错题归到章节",
          "重点补第 4、5 章：积分表默写 → 凑微分 → 分部 → 换元换限 → 变上限",
          "每道错题写一句话：错在概念、公式还是步骤；回到对应 kpt 与易错清单",
          "把「真题演练」重置后再做一遍，目标客观题 24/24、主观题步骤完整"]),
        ("第三轮 · 速查", "D-1", "进考场时脑子里带着的东西",
         ["「必背速查」点「遮住右列自测」过两遍：先默写，再展开核对",
          "只看各章易错清单和下面的考场策略，不再开新题",
          "把常用结论抄一遍：等价无穷小、导数表、积分表、偶倍奇零",
          "早睡。计算题的准确率靠清醒，不靠熬夜"]),
    ]
    out = ['<div class="mf-steps">']
    for title, time, goal, lis in items:
        out.append(
            '<div class="mf-step"><div class="st-h"><b>%s</b><em>%s</em></div><p>%s</p><ul class="tight">%s</ul></div>'
            % (title, time, goal, "".join("<li>%s</li>" % x for x in lis))
        )
    out.append("</div>")
    return "".join(out)


def build():
    req_table = sect_table([
        ("<b>第 1 章 函数与极限</b><span class=\"pg\">9 节 · 36 分</span>",
         "极限运算法则；两个重要极限与等价无穷小求极限；用定义算/证简单极限",
         "<b>理解</b>：数列与函数极限定义、无穷小/无穷大、无穷小比较<br><b>了解</b>：极限存在准则、反函数与复合函数、初等函数连续性"),
        ("<b>第 2 章 导数与微分</b><span class=\"pg\">5 节 · 32 分</span>",
         "求导法则；初等、复合、隐函数、参数方程求导；初等函数高阶导",
         "<b>理解</b>：导数定义、高阶导定义、几何意义<br><b>了解</b>：微分概念与微分公式、运算法则"),
        ("<b>第 3 章 中值定理与导数应用</b><span class=\"pg\">4 节 · 32 分</span>",
         "洛必达法则；极值、最值；单调性、凹凸性；中值定理的应用（证明）",
         "<b>理解</b>：极值/最值、单调、凹凸概念<br><b>了解</b>：中值定理的陈述与证明"),
        ("<b>第 4 章 不定积分</b><span class=\"pg\">3 节 · 期中未考</span>",
         "不定积分性质；第一类换元（凑微分）；分部积分",
         "<b>理解</b>：不定积分概念、原函数关系<br><b>了解</b>：第二类换元、基本积分表（但做题必须熟）"),
        ("<b>第 5 章 定积分</b><span class=\"pg\">3 节 · 期中未考</span>",
         "定积分性质；牛顿–莱布尼茨公式；换元与分部；积分上限函数求导",
         "<b>理解</b>：定积分概念、与不定积分的差异<br><b>了解</b>：积分中值定理的证明"),
    ])

    no_exam = bullets([
        "<b>第 3 章</b>：3.3 泰勒公式、3.6 函数图形描绘、3.7 曲率 —— 大纲的第三章只有 3.1、3.2、3.4、3.5 四节，课件与作业也止于 3.5。",
        "<b>第 4 章</b>：4.4 有理函数积分（大纲只列 4.1–4.3）；但简单的拆项、配方仍要会，它们出现在 4.1–4.2 的例题里。",
        "<b>第 5 章</b>：5.4 反常积分、5.5 定积分的应用（面积/体积/物理）都不在大纲里；第 6 章起的多元函数、级数、微分方程属 B2。",
    ])

    inner = (
        '<p class="lead">先看这一页，再决定时间怎么花。下面四块分别是：课程与考试规则、期末到底考到哪、'
        "期中卷怎么出题、以及按剩余天数排的三轮路线。所有条目都能在页面里找到落点，不用另翻资料。</p>"
        + mod("M1", "课程档案与考试规则", "数字来自教学大纲（2026-09-10 修订）",
              '<div class="sect-h" id="ov-m1">课程档案<span class="pgx">学分 · 学时 · 成绩构成</span></div>'
              + kpis()
              + '<div class="callout ok"><p><b>总评怎么算：</b>平时 20% + 随堂检测 5% + 期中 15% + 期末 60%。'
                "期末 60 分是单项最大权重；期中 15 分已经盖棺，复习的重心全部放在期末。</p></div>")
        + mod("M2", "期末范围：第 1–5 章，24 节", "一张图 + 大纲要求分层 + 明确不考的内容",
              '<div class="sect-h" id="ov-m2">范围与要求<span class="pgx">按教学大纲逐章整理</span></div>'
              + svg_map()
              + '<h4 class="mf-sub">大纲把每一章的要求分成三档</h4>'
              + req_table
              + '<h4 class="mf-sub">明确不在这张卷子里的内容</h4>'
              + no_exam
              + '<div class="mf-note"><b>说明：</b>本页按教学大纲列出的节次与 2026 年实际课件整理。'
                "若任课老师在考前给出更细的范围或题型，以老师通知为准；多学的内容不亏，但别把时间花在不考的大块上。</div>")
        + mod("M3", "期中卷告诉我们怎么考", "100 分拆到 17 道题，反推期末的出题习惯",
              '<div class="sect-h" id="ov-m3">分值分布与考点映射<span class="pgx">2026 高数 B1 期中真题</span></div>'
              + '<h4 class="mf-sub">期中卷面各章分值</h4>'
              + bars()
              + '<p class="mf-memo-tip">统计口径：按题目主要考点归章；「选 2」同时考第 1 章（有界与收敛）和第 2 章（可导与连续），4 分计入第 2 章。'
                "第 4、5 章期中没有考，期末的范围包含它们。</p>"
              + '<h4 class="mf-sub">17 道题逐一拆开</h4>'
              + map_table()
              + '<div class="callout"><p><b>能读出的三条规律：</b>① 客观题 44 分几乎全是「一句话判断 + 一个公式」，'
                "概念题（可导/连续、有界/收敛、驻点/极值）每年都换着问；② 计算与证明 56 分里，中值定理证明和导数应用是固定的大题；"
                "③ 极限计算可以单独出 16 分，等价无穷小与 1<sup>∞</sup> 型必须练到条件反射。</p></div>")
        + mod("M4", "三轮复习路线", "按剩余天数倒着排，每天 2–3 小时",
              '<div class="sect-h" id="ov-m4">三轮复习路线<span class="pgx">回炉 → 题型 → 速查</span></div>'
              + steps()
              + '<div class="mf-note ok"><b>怎么用这个页面：</b>每个单元右上角有「标记已学」，'
                "读完一章点一下，侧栏会记录进度；例题卡点「遮住解答」先自己做；真题演练和冲刺计划会自动记住你的进度（只保存在这台设备）。</div>")
    )
    head = unit_head("00", "考试情报", "总览 · 备考先看这页", "依据：教学大纲 2026-09-10 修订版 · 同济第八版课件 1–5 章 · 2026 期中真题及参考答案 · 第一章小测答案", "overview")
    return '<section class="unit mth" id="overview" data-unit="overview" data-title="考试情报">\n%s\n%s\n</section>' % (head, inner)
