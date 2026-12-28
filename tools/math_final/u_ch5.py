# -*- coding: utf-8 -*-
"""第 5 章 定积分。"""
from common import (mod, unit_head, sect_table, kpt, pit, eg, exset, qk_block,
                    fml, fm, fr, lm, bullets)


def build():
    head = unit_head("05", "定积分", "第 5 章 · 3 节 · 期中未考",
                     "课件 3 节（5.1 / 5.2 / 5.3）　·　期中未考，期末新增　·　核心：变上限求导 / 牛顿–莱布尼茨 / 换元换限 / 分部", "ch5")

    qk = qk_block(
        "ch5",
        [
            '牛顿–莱布尼茨公式：f 在 [a, b] 连续，F′ = f ⇒ ∫<sub>a</sub><sup>b</sup> f(x)dx = F(b) − F(a)',
            '变限积分求导：' + fr("d", "dx") + ' ∫<sub>a</sub><sup>φ(x)</sup> f(t)dt = f(φ(x))φ′(x)；上下限都是函数时 = f(φ)φ′ − f(ψ)ψ′',
            '定积分换元：换元必换限（上限对上限、下限对下限），不回代；对称区间「偶倍奇零」',
        ],
        [
            '<b>换元不换限</b>是本章第一号失分点；只凑微分（配元）时不换限，两种写法别混。',
            '<b>分段函数、含绝对值的被积函数</b>必须按零点拆区间后逐段用 N-L，不能直接代。',
            '<b>变上限求导：</b>上限是复合函数要乘 φ′(x)；被积函数里含 x 时先提出 x 或换元，再求导。',
        ],
        [
            ("计算：N-L、换元、分部（期末新增）", "约 12–16 分"),
            ("变上限：求导、极限、单调性证明", "重点 · 易出证明"),
            ("性质：比较大小、估值（小题）", "选择/填空"),
        ],
        "4–5 小时",
        col3="期末怎么考",
    )

    lead = ('<p class="lead">第 5 章把「积分」从一个函数族变成一个数：∫<sub>a</sub><sup>b</sup> f(x)dx 是和式极限，'
            '也是面积（带符号）。它和第 4 章的区别一句话——<b>不定积分是函数族（带 +C），定积分是一个数</b>。'
            '期末里这一章最值得投入的是两件事：变上限函数怎么求导，以及 N-L 公式配合换元、分部怎么算对。</p>')

    m1 = mod("M1", "节与必会", "按教学大纲与课件节次 · 这一节必须会什么、期末怎么考", sect_table([
        ('<a href="#ch5-s1">第一节 定积分的概念与性质</a><span class="pg">5.1</span>',
         "和式极限定义、可积条件、几何意义、性质、估值、积分中值定理",
         "选择/填空：比较积分大小、估值；和式极限转定积分"),
        ('<a href="#ch5-s2">第二节 微积分基本公式</a><span class="pg">5.2</span>',
         "变上限函数及其导数、牛顿–莱布尼茨公式",
         "核心：变上限 + 洛必达求极限、N-L 计算、单调性证明（例 3、4）"),
        ('<a href="#ch5-s3">第三节 定积分的换元法和分部积分法</a><span class="pg">5.3</span>',
         "换元必换限、配元不换限、偶倍奇零、定积分分部",
         "计算题主角：三角代换、根式代换、分段函数、分部带上下限"),
    ]))

    s1 = ('<div class="sect-h" id="ch5-s1">第一节 定积分的概念与性质<span class="pgx">5.1 · 7 条</span></div>\n'
          + kpt("ch5-s1", [
              ("定积分的定义", "分割、近似、求和、取极限：∫<sub>a</sub><sup>b</sup> f(x)dx = lim<sub>λ→0</sub> Σ<sub>i=1..n</sub> f(ξ<sub>i</sub>)Δx<sub>i</sub>，其中 λ = max Δx<sub>i</sub>。定积分只与 f 和区间 [a, b] 有关，与积分变量的字母无关。"),
              ("可积的充分条件", "f 在 [a, b] 上连续 ⇒ 可积；f 在 [a, b] 上有界且只有有限个间断点 ⇒ 可积。几何意义：曲线与 x 轴之间各部分面积的<b>代数和</b>（上方为正、下方为负）。"),
              ("线性与区间可加", "∫<sub>a</sub><sup>b</sup>[k<sub>1</sub>f + k<sub>2</sub>g]dx = k<sub>1</sub>∫<sub>a</sub><sup>b</sup>f dx + k<sub>2</sub>∫<sub>a</sub><sup>b</sup>g dx；∫<sub>a</sub><sup>b</sup>f = ∫<sub>a</sub><sup>c</sup>f + ∫<sub>c</sub><sup>b</sup>f（c 可在 [a, b] 内或外）；∫<sub>a</sub><sup>a</sup>f = 0，∫<sub>a</sub><sup>b</sup>f = −∫<sub>b</sub><sup>a</sup>f。"),
              ("保序性与绝对值不等式", "在 [a, b] 上 f(x) ≥ 0 ⇒ ∫<sub>a</sub><sup>b</sup>f ≥ 0；f(x) ≤ g(x) ⇒ ∫<sub>a</sub><sup>b</sup>f ≤ ∫<sub>a</sub><sup>b</sup>g；|∫<sub>a</sub><sup>b</sup>f| ≤ ∫<sub>a</sub><sup>b</sup>|f|。"),
              ("估值定理", "m ≤ f(x) ≤ M ⇒ m(b − a) ≤ ∫<sub>a</sub><sup>b</sup>f(x)dx ≤ M(b − a)（a &lt; b）。证明不等式或估算积分值的标准工具（例 2）。"),
              ("积分中值定理", "f 在 [a, b] 连续 ⇒ 存在 ξ ∈ [a, b]，使 ∫<sub>a</sub><sup>b</sup>f(x)dx = f(ξ)(b − a)。f 在 [a, b] 上的平均值 = " + fr("1", "b − a") + "∫<sub>a</sub><sup>b</sup> f(x)dx。"),
              ("和式极限转定积分", "lim<sub>n→∞</sub> " + fr("1", "n") + " Σ<sub>i=1..n</sub> f(" + fr("i", "n") + ") = ∫<sub>0</sub><sup>1</sup> f(x)dx。步骤：提 1/n → 凑 i/n → 写出 f 与区间 → 算积分。例：lim " + fr("1<sup>p</sup> + 2<sup>p</sup> + … + n<sup>p</sup>", "n<sup>p+1</sup>") + " = ∫<sub>0</sub><sup>1</sup>x<sup>p</sup>dx = " + fr("1", "p+1") + "（p &gt; −1）。"),
          ]))

    s2 = ('<div class="sect-h" id="ch5-s2">第二节 微积分基本公式<span class="pgx">5.2 · 7 条</span></div>\n'
          + kpt("ch5-s2", [
              ("变上限函数", "Φ(x) = ∫<sub>a</sub><sup>x</sup> f(t)dt；若 f 在 [a, b] 连续，则 Φ 在 [a, b] 可导且 Φ′(x) = f(x)（原函数存在定理）。几何上，这证明了连续函数的原函数一定存在。"),
              ("变限求导公式", fr("d", "dx") + " ∫<sub>a</sub><sup>φ(x)</sup> f(t)dt = f(φ(x))·φ′(x)；" + fr("d", "dx") + " ∫<sub>ψ(x)</sub><sup>φ(x)</sup> f(t)dt = f(φ(x))φ′(x) − f(ψ(x))ψ′(x)；" + fr("d", "dx") + " ∫<sub>x</sub><sup>b</sup> f(t)dt = −f(x)。"),
              ("被积函数含 x 的处理", "∫<sub>0</sub><sup>x</sup>(x − t)f(t)dt = x∫<sub>0</sub><sup>x</sup>f(t)dt − ∫<sub>0</sub><sup>x</sup>t f(t)dt（先把 x 提出来，再求导）；或令 u = x − t 换元，把 x 移出被积函数。"),
              ("变上限 + 洛必达", "分子是变上限积分的 0/0 型极限：分子按变限公式求导、分母照常求导，再化简。例 3：lim<sub>x→0</sub> (∫<sub>0</sub><sup>cos x</sup> e<sup>−t²</sup>dt)/x² = " + fr("1", "2e") + "。"),
              ("变上限 + 单调性", "F(x) = ∫<sub>0</sub><sup>x</sup> t f(t)dt ⁄ ∫<sub>0</sub><sup>x</sup> f(t)dt（f 连续且 f &gt; 0）：F′ = f(x)∫<sub>0</sub><sup>x</sup>(x − t)f(t)dt ⁄ (∫<sub>0</sub><sup>x</sup>f)² &gt; 0 ⇒ F 单调递增（例 4）。"),
              ("牛顿–莱布尼茨公式", "设 f 在 [a, b] 连续，F 是 f 在 [a, b] 上的任一原函数 ⇒ ∫<sub>a</sub><sup>b</sup> f(x)dx = F(b) − F(a) = [F(x)]<sub>a</sub><sup>b</sup>。它把定积分（数）与原函数（函数）连了起来。"),
              ("使用前提与分段", "N-L 要求被积函数在 [a, b] 上可积且有原函数。含绝对值、分段函数、分母在区间内为零（如 ∫<sub>−1</sub><sup>1</sup> dx/x² 不能直接算）时，先按分界点把区间拆开，再逐段使用 N-L 相加。"),
          ]))

    s3 = ('<div class="sect-h" id="ch5-s3">第三节 定积分的换元法和分部积分法<span class="pgx">5.3 · 8 条</span></div>\n'
          + kpt("ch5-s3", [
              ("定积分换元公式", "设 x = φ(t) 在 [α, β]（或 [β, α]）上连续可导，φ(α) = a、φ(β) = b，且 φ(t) 的值落在 [a, b] 内 ⇒ ∫<sub>a</sub><sup>b</sup> f(x)dx = ∫<sub>α</sub><sup>β</sup> f(φ(t))φ′(t)dt。"),
              ("换元必换限，配元不换限", "令 x = φ(t)：下限 a 对应 t = α、上限 b 对应 t = β，算完<b>不必回代</b>；只凑微分（如 ∫<sub>0</sub><sup>π/2</sup> cos⁵x sin x dx = −∫<sub>0</sub><sup>π/2</sup> cos⁵x d cos x）时上下限仍是 x 的值，不换限。"),
              ("对称区间：偶倍奇零", "f 在 [−a, a] 连续：f 为偶函数 ⇒ ∫<sub>−a</sub><sup>a</sup> f = 2∫<sub>0</sub><sup>a</sup> f；f 为奇函数 ⇒ ∫<sub>−a</sub><sup>a</sup> f = 0。动手前先查奇偶（例 7）。"),
              ("周期函数与常用值", "f 以 T 为周期且连续 ⇒ ∫<sub>a</sub><sup>a+T</sup> f = ∫<sub>0</sub><sup>T</sup> f。常用：∫<sub>0</sub><sup>π</sup> sin x dx = 2；∫<sub>0</sub><sup>2π</sup> sin x dx = 0；∫<sub>0</sub><sup>2π</sup>|sin x|dx = 4；∫<sub>0</sub><sup>a</sup>√(a² − x²)dx = πa²/4；∫<sub>0</sub><sup>π/2</sup> cos⁵x sin x dx = 1/6。"),
              ("定积分的分部积分", "∫<sub>a</sub><sup>b</sup> u(x)v′(x)dx = [u(x)v(x)]<sub>a</sub><sup>b</sup> − ∫<sub>a</sub><sup>b</sup> u′(x)v(x)dx；先把 uv 在上下限处相减，再处理剩下的积分（例 11）。"),
              ("换元 + 分部（两块一起用）", "∫<sub>1</sub><sup>e</sup> sin(ln x)dx：令 t = ln x ⇒ ∫<sub>0</sub><sup>1</sup> e<sup>t</sup> sin t dt = " + fr("e(sin 1 − cos 1) + 1", "2") + "；∫<sub>0</sub><sup>1</sup> e<sup>√x</sup>dx：令 t = √x ⇒ 2∫<sub>0</sub><sup>1</sup> t e<sup>t</sup>dt = 2（例 9、10）。"),
              ("分段函数与平移代换", "∫<sub>1</sub><sup>4</sup> f(x − 2)dx：令 t = x − 2 ⇒ ∫<sub>−1</sub><sup>2</sup> f(t)dt，再按 f 的分段点把区间拆开逐段积分（例 12）。"),
              ("误差与符号检查", "定积分的结果是数，不带 +C；换元后不要回代 x；若被积函数在区间上为负，结果可以是负数（面积要另取绝对值）。"),
          ]))

    m2 = mod("M2", "逐节知识点", "按课件节次 · 定义 / 条件 / 公式 / 套路", s1 + s2 + s3)

    egs = (
        eg(1, '用定积分表示极限 ' + lm("n→∞") + ' ' + fr("1<sup>p</sup> + 2<sup>p</sup> + … + n<sup>p</sup>", "n<sup>p+1</sup>") + '，并求值（p &gt; −1）。<span class="qz-tag">5.1 例 2</span>',
           '原式 = lim<sub>n→∞</sub> ' + fr("1", "n") + ' Σ<sub>i=1..n</sub> (' + fr("i", "n") + ')<sup>p</sup> = ∫<sub>0</sub><sup>1</sup> x<sup>p</sup>dx = [<span class="fr"><span class="n">x<sup>p+1</sup></span><span class="d">p+1</span></span>]<sub>0</sub><sup>1</sup> = <b>' + fr("1", "p+1") + '</b>。',
           '和式极限三步：提 1/n → 把剩余部分写成 i/n 的函数 → 确定区间 [0, 1]；p = 1 时就是 1/2，可用来验算。', "和式极限"),
        eg(2, '证明：1 ≤ ∫<sub>0</sub><sup>π/2</sup> ' + fr("sin x", "x") + ' dx ≤ ' + fr("π", "2") + '。<span class="qz-tag">5.1 例 3</span>',
           '设 f(x) = ' + fr("sin x", "x") + '，x ∈ (0, π/2)。f′(x) = ' + fr("x cos x − sin x", "x²") + ' &lt; 0（因为 tan x &gt; x），所以 f 单调递减。<br>于是 f(π/2) &lt; f(x) &lt; f(0<sup>+</sup>)，即 ' + fr("2", "π") + ' &lt; ' + fr("sin x", "x") + ' &lt; 1。<br>在 [0, π/2] 上积分（区间长 π/2）：' + fr("2", "π") + '·' + fr("π", "2") + ' ≤ 原式 ≤ 1·' + fr("π", "2") + '，即 <b>1 ≤ 原式 ≤ π/2</b>。',
           '估值两步：先求被积函数在区间上的最大、最小值（求导判单调）；再乘区间长度 b − a。端点 f(0) 无定义要取极限 f(0<sup>+</sup>) = 1。', "估值"),
        eg(3, '求 ' + lm("x→0") + ' ' + fr('∫<sub>0</sub><sup>cos x</sup> e<sup>−t²</sup>dt', "x²") + '。<span class="qz-tag">5.2 例 1</span>',
           '0/0 型，用洛必达：分子求导 = e<sup>−cos²x</sup>·(cos x)′ = −e<sup>−cos²x</sup>sin x；分母求导 = 2x。<br>原式 = lim<sub>x→0</sub> ' + fr("−e<sup>−cos²x</sup> sin x", "2x") + ' = ' + fr("e<sup>−1</sup>", "2") + ' = <b>' + fr("1", "2e") + '</b>。',
           '上限是 cos x，求导时必须乘 (cos x)′ = −sin x；再与分母的 2x 约成 sin x/(2x) → 1/2。', "变上限"),
        eg(4, '设 f(x) 在 [0, +∞) 内连续且 f(x) &gt; 0，证明 F(x) = ' + fr('∫<sub>0</sub><sup>x</sup> t f(t)dt', '∫<sub>0</sub><sup>x</sup> f(t)dt') + ' 在 (0, +∞) 内单调递增。<span class="qz-tag">5.2 例 3</span>',
           'F′(x) = ' + fr('x f(x)∫<sub>0</sub><sup>x</sup> f(t)dt − f(x)∫<sub>0</sub><sup>x</sup> t f(t)dt', '(∫<sub>0</sub><sup>x</sup> f(t)dt)²') + '<br>= ' + fr('f(x)∫<sub>0</sub><sup>x</sup> (x − t)f(t)dt', '(∫<sub>0</sub><sup>x</sup> f(t)dt)²') + '。<br>因 f &gt; 0，且 x &gt; 0 时 ∫<sub>0</sub><sup>x</sup>(x − t)f(t)dt &gt; 0，故 F′(x) &gt; 0，F 在 (0, +∞) 单调递增。',
           '变上限积分的商的求导 + 把积分号下的 x 提出来：∫<sub>0</sub><sup>x</sup>(x − t)f(t)dt 的被积函数非负且不恒为零，所以积分 &gt; 0。', "变上限证明"),
        eg(5, '计算 ∫<sub>−1</sub><sup>√3</sup> ' + fr("dx", "1 + x²") + '。<span class="qz-tag">5.2 例 4</span>',
           '原式 = [arctan x]<sub>−1</sub><sup>√3</sup> = arctan√3 − arctan(−1) = ' + fr("π", "3") + ' − (−' + fr("π", "4") + ') = <b>' + fr("7π", "12") + '</b>。',
           '直接套公式；注意 arctan(−1) = −π/4，减去负数变加号。若上限是 3 而不是 √3，答案就不是 7π/12——别背答案，背公式。', "N-L"),
        eg(6, '计算 ∫<sub>0</sub><sup>a</sup> √(a² − x²)dx（a &gt; 0）。<span class="qz-tag">5.3 例 1</span>',
           '令 x = a sin t，dx = a cos t dt；x: 0 → a 对应 t: 0 → π/2。<br>原式 = ∫<sub>0</sub><sup>π/2</sup> a²cos²t dt = ' + fr("a²", "2") + '∫<sub>0</sub><sup>π/2</sup>(1 + cos 2t)dt = ' + fr("a²", "2") + '[t + ' + fr("1", "2") + 'sin 2t]<sub>0</sub><sup>π/2</sup> = <b>' + fr("πa²", "4") + '</b>。',
           '这是四分之一圆的面积，结果可用来检查；换元后上下限换成 t 的值，最后不再回代 x。', "三角代换"),
        eg(7, '计算 ∫<sub>0</sub><sup>4</sup> ' + fr("x + 2", "√(2x + 1)") + 'dx。<span class="qz-tag">5.3 例 2</span>',
           '令 t = √(2x + 1)，则 x = ' + fr("t² − 1", "2") + '，dx = t dt；x: 0 → 4 对应 t: 1 → 3。<br>原式 = ∫<sub>1</sub><sup>3</sup> ' + fr("(t² − 1)/2 + 2", "t") + '·t dt = ' + fr("1", "2") + '∫<sub>1</sub><sup>3</sup>(t² + 3)dt<br>= ' + fr("1", "2") + '[' + fr("t³", "3") + ' + 3t]<sub>1</sub><sup>3</sup> = ' + fr("1", "2") + '[(9 + 9) − (' + fr("1", "3") + ' + 3)] = <b>' + fr("22", "3") + '</b>。',
           '根式代换 t = √(2x+1) 同时换掉 dx（dx = t dt）；上下限 x 的值换成 t 的值 1 → 3。', "根式代换"),
        eg(8, '计算 ∫<sub>−5</sub><sup>5</sup> ' + fr("x³ sin²x", "x⁴ + 2x² + 1") + 'dx。<span class="qz-tag">5.3 例 4</span>',
           '被积函数 f(x) = ' + fr("x³ sin²x", "(x² + 1)²") + '：f(−x) = −f(x)，是奇函数；区间 [−5, 5] 关于原点对称。<br>所以原式 = <b>0</b>。',
           '对称区间第一反应：查奇偶。分母 x⁴ + 2x² + 1 是偶函数，x³ 是奇函数，sin²x 是偶函数 ⇒ 整体为奇。', "偶倍奇零"),
        eg(9, '计算 ∫<sub>1</sub><sup>e</sup> sin(ln x)dx。<span class="qz-tag">5.3 例 8</span>',
           '令 t = ln x，则 x = e<sup>t</sup>，dx = e<sup>t</sup>dt；x: 1 → e 对应 t: 0 → 1。<br>原式 = ∫<sub>0</sub><sup>1</sup> e<sup>t</sup> sin t dt。两次分部（例 4.3-9 的定积分版）：<br>= ' + fr("1", "2") + '[e<sup>t</sup>(sin t − cos t)]<sub>0</sub><sup>1</sup> = ' + fr("e(sin 1 − cos 1) + 1", "2") + '。',
           '换元后变成标准循环型；分部时 [uv]<sub>a</sub><sup>b</sup> 要代入上下限，最后减下限时代入 t = 0 得 −(−1) = +1。', "换元+分部"),
        eg(10, '计算 ∫<sub>0</sub><sup>1</sup> e<sup>√x</sup>dx。<span class="qz-tag">5.3 例 9</span>',
           '令 t = √x，则 x = t²，dx = 2t dt；x: 0 → 1 对应 t: 0 → 1。<br>原式 = 2∫<sub>0</sub><sup>1</sup> t e<sup>t</sup>dt = 2[t e<sup>t</sup> − e<sup>t</sup>]<sub>0</sub><sup>1</sup> = 2[(e − e) − (0 − 1)] = <b>2</b>。',
           'e<sup>√x</sup> 不能直接积：先换元去根号，再分部；注意 (t − 1)e<sup>t</sup> 在 1 处为 0、在 0 处为 −1。', "换元+分部"),
        eg(11, '计算 ∫<sub>0</sub><sup>1/2</sup> arcsin x dx。<span class="qz-tag">5.3 例 7</span>',
           'u = arcsin x，dv = dx ⇒ v = x。<br>原式 = [x arcsin x]<sub>0</sub><sup>1/2</sup> − ∫<sub>0</sub><sup>1/2</sup> ' + fr("x", "√(1 − x²)") + 'dx<br>= ' + fr("1", "2") + '·' + fr("π", "6") + ' + [√(1 − x²)]<sub>0</sub><sup>1/2</sup> = ' + fr("π", "12") + ' + ' + fr("√3", "2") + ' − 1。',
           '∫x/√(1 − x²)dx = −√(1 − x²) + C（凑微分：x dx = −½d(1 − x²)）；代入上下限时注意减去 √1 = 1。', "分部"),
        eg(12, '设 f(x) = {' + fr("1", "1 + cos x") + ', −π &lt; x &lt; 0；x e<sup>−x²</sup>, x ≥ 0}，计算 ∫<sub>1</sub><sup>4</sup> f(x − 2)dx。<span class="qz-tag">5.3 例 10</span>',
           '令 t = x − 2，则 dx = dt；x: 1 → 4 对应 t: −1 → 2。<br>原式 = ∫<sub>−1</sub><sup>2</sup> f(t)dt = ∫<sub>−1</sub><sup>0</sup> ' + fr("dt", "1 + cos t") + ' + ∫<sub>0</sub><sup>2</sup> t e<sup>−t²</sup>dt。<br>第一段：∫<sub>−1</sub><sup>0</sup> ' + fr("1", "2") + 'sec²' + fr("t", "2") + 'dt = [tan' + fr("t", "2") + ']<sub>−1</sub><sup>0</sup> = tan' + fr("1", "2") + '；<br>第二段：−' + fr("1", "2") + '[e<sup>−t²</sup>]<sub>0</sub><sup>2</sup> = ' + fr("1 − e<sup>−4</sup>", "2") + '。<br>所以原式 = <b>tan' + fr("1", "2") + ' + ' + fr("1 − e<sup>−4</sup>", "2") + '</b>。',
           '分段函数的定积分：先换元（t = x − 2）把 x 的区间变成 t 的区间，再按 f 的分段点 0 拆开；1/(1 + cos t) = ½sec²(t/2) 是半角公式。', "分段函数"),
    )

    m3 = mod("M3", "典型例题", "先点「遮住解答」自己做，再展开对照", egs)

    m4 = mod("M4", "易错点与对点自测", "扣分常从这里开始；自测先做再展开",
             '<div class="sect-h">易错清单<span class="pgx">按定积分常见失分点整理</span></div>'
             + pit([
                 "<b>换元必换限：</b>令 x = φ(t) 后上下限同时换成 t 的值，且不必回代；只凑微分（配元）时上下限仍是 x 的值，两种写法别混。",
                 "<b>用 N-L 前先检查被积函数：</b>含绝对值、分段函数、区间内有分母零点（如 1/x 跨 0）必须先拆区间，否则结果荒谬（如 ∫<sub>−1</sub><sup>1</sup> dx/x² 不能直接算）。",
                 "<b>变限求导：</b>上限是复合函数 φ(x) 要乘 φ′(x)；∫<sub>x</sub><sup>b</sup> 求导带负号；被积函数含 x 时先提出 x 或换元。",
                 "<b>对称区间先看奇偶：</b>偶倍奇零；奇偶不明显时用 x = −t 换元拆半区间。",
                 "<b>定积分的结果是一个数，不是函数：</b>不带 +C；换元后不要画蛇添足回代 x。",
                 "<b>面积是 ∫|f| 不是 ∫f：</b>∫<sub>0</sub><sup>2π</sup> sin x dx = 0，但曲线与 x 轴围成的面积是 4。",
                 "<b>和式极限：</b>先提 1/n，再凑 i/n；f 与区间 [0, 1] 要写对，别把区间写成 [0, n]。",
                 "<b>区间可加性对 a、b、c 的位置没有要求：</b>c 在 [a, b] 外也成立（用于拆掉绝对值或分段点）。",
             ])
             + '<div class="sect-h">对点自测<span class="pgx">4 题 · 先动笔再展开</span></div>'
             + exset([
                 ('计算 ∫<sub>−2</sub><sup>2</sup> (x³ cos x + √(4 − x²))dx。',
                  '拆成两项：x³ cos x 是奇函数，在对称区间上积分为 0；√(4 − x²) 是偶函数，积分 = 2∫<sub>0</sub><sup>2</sup>√(4 − x²)dx = 2·' + fr("π·4", "4") + ' = <b>2π</b>。',
                  '对称区间先分奇偶；∫<sub>0</sub><sup>a</sup>√(a² − x²)dx = πa²/4（四分之一圆）。'),
                 ('计算 ∫<sub>0</sub><sup>π/2</sup> cos⁵x sin x dx。',
                  '配元不换限：原式 = −∫<sub>0</sub><sup>π/2</sup> cos⁵x d(cos x) = −[' + fr("cos⁶x", "6") + ']<sub>0</sub><sup>π/2</sup> = 0 − (−' + fr("1", "6") + ') = <b>' + fr("1", "6") + '</b>。<br>也可令 t = cos x：x: 0 → π/2 对应 t: 1 → 0，得 ∫<sub>1</sub><sup>0</sup> t⁵(−dt) = ∫<sub>0</sub><sup>1</sup> t⁵dt = 1/6。',
                  '两种写法等价：换元 t = cos x 时注意下限 1、上限 0，dt = −sin x dx 的负号正好把上下限翻回来。'),
                 ('求 ' + lm("x→0") + ' ' + fr('∫<sub>0</sub><sup>x</sup> sin t² dt', "x³") + '。',
                  '0/0 型，洛必达：分子求导 = sin x²，分母求导 = 3x²。<br>原式 = lim<sub>x→0</sub> ' + fr("sin x²", "3x²") + ' = lim ' + fr("x²", "3x²") + ' = <b>' + fr("1", "3") + '</b>。',
                  '上限是 x：∫<sub>0</sub><sup>x</sup> sin t²dt 求导就是 sin x²（把 t 换成上限）；再用 sin u ~ u。'),
                 ('比较 ∫<sub>0</sub><sup>1</sup> x dx 与 ∫<sub>0</sub><sup>1</sup> ln(1 + x)dx 的大小。',
                  '在 (0, 1] 上 x &gt; ln(1 + x)（例：f(x) = x − ln(1 + x)，f′(x) = 1 − 1/(1 + x) = x/(1 + x) &gt; 0，f(0) = 0）。<br>由保序性，∫<sub>0</sub><sup>1</sup>x dx &gt; ∫<sub>0</sub><sup>1</sup>ln(1 + x)dx（前者 = 1/2，后者 = 2ln2 − 1 ≈ 0.386）。',
                  '比较积分先比较被积函数；作差求导判号是最稳的证法。'),
             ]))

    inner = lead + m1 + m2 + m3 + m4
    return '<section class="unit mth" id="ch5" data-unit="ch5" data-title="定积分">\n' + head + "\n" + qk + "\n" + inner + "\n</section>"
