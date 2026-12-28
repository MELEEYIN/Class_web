# -*- coding: utf-8 -*-
"""第 2 章 导数与微分。"""
from common import (mod, unit_head, sect_table, kpt, pit, eg, exset, qk_block,
                    fml, fm, fr, lm, bullets)


def build():
    head = unit_head("02", "导数与微分", "第 2 章 · 5 节 · 期中 32 分",
                     "课件 5 节　·　期中已考 32 分　·　核心：求导法则 / 复合与隐函数 / 参数方程 / 微分", "ch2")

    qk = qk_block(
        "ch2",
        [
            '导数定义与几何意义：f′(x<sub>0</sub>) = ' + lm("Δx→0") + ' ' + fr("f(x<sub>0</sub>+Δx) − f(x<sub>0</sub>)", "Δx") + '，几何上是切线斜率 k = f′(x<sub>0</sub>)',
            '复合函数链式法则：y = f(u)、u = g(x) ⇒ ' + fr("dy", "dx") + ' = f′(u)·g′(x)，由外向内逐层求导再相乘',
            '参数方程：' + fr("dy", "dx") + ' = ' + fr("y′(t)", "x′(t)") + '；二阶导 ' + fr("d²y", "dx²") + ' = ' + fr("d/dt [ y′(t)/x′(t) ]", "x′(t)") + '（不是 y″/x″）',
        ],
        [
            '<b>参数方程的二阶导</b>不是 y″(t)/x″(t)：先对一阶导（t 的函数）求导，再除以 x′(t)。',
            '<b>求 dy 的答案要带 dx</b>：dy = y′ dx；期中填 4 的答案里漏写 dx 直接扣分。',
            '<b>隐函数求导时 y 是 x 的函数</b>：对 xy 求导得 y + xy′，对 y² 求导得 2yy′；幂指函数先取对数。',
        ],
        [
            ("单选/判断：可导与连续、分段可导", "6 分"),
            ("选择/填空：复合求导、隐函数、幂指函数微分", "16 分"),
            ("计算：参数方程一阶、二阶导", "10 分"),
            ("备用：导数定义极限变形、切线方程", "小题常客"),
        ],
        "3–4 小时",
        col3="期中怎么考",
    )

    lead = ('<p class="lead">第 2 章是「算」的章节：把基本导数表背到条件反射，再按类型套方法。'
            '期中卷在这里出了 32 分——两道判断/选择考概念（可导与连续、分段点），两道填空考隐函数与幂指函数微分，'
            '一道 10 分大题考参数方程的一阶、二阶导。<b>本章没有证明题</b>，分数全靠步骤规范。</p>')

    m1 = mod("M1", "节与必会", "按教学大纲与课件节次 · 这一节必须会什么、期末怎么考", sect_table([
        ('<a href="#ch2-s1">第一节 导数概念</a><span class="pg">2.1</span>',
         "导数定义、左右导数、几何意义、可导与连续的关系",
         "判 2：连续 ⇒ 可导（×）；选 2：可导是连续的充分条件；选 3：分段点可导性"),
        ('<a href="#ch2-s2">第二节 函数的求导法则</a><span class="pg">2.2</span>',
         "四则、复合链式、反函数、基本导数表",
         "选 4：y = ln(1 + sin x²) 求导；所有计算题的第一步"),
        ('<a href="#ch2-s3">第三节 高阶导数</a><span class="pg">2.3</span>',
         "二阶与 n 阶导、常用 n 阶公式、莱布尼茨公式",
         "参数方程二阶导要用到；小题可能问 sin x、e<sup>ax</sup> 的 n 阶导"),
        ('<a href="#ch2-s4">第四节 隐函数及参数方程求导</a><span class="pg">2.4</span>',
         "隐函数求导、对数求导法、参数方程一阶与二阶导",
         "填 4、填 5、计 1（共 18 分）：本章分值最重的一节"),
        ('<a href="#ch2-s5">第五节 函数的微分</a><span class="pg">2.5</span>',
         "微分定义、几何意义、一阶微分形式不变性、近似计算",
         "填 4 的答案要写成 dy = … dx；隐式方程整体求微分"),
    ]))

    s1 = ('<div class="sect-h" id="ch2-s1">第一节 导数概念<span class="pgx">2.1 · 6 条</span></div>\n'
          + kpt("ch2-s1", [
              ("导数定义", "f′(x<sub>0</sub>) = lim<sub>Δx→0</sub> [f(x<sub>0</sub>+Δx) − f(x<sub>0</sub>)]/Δx = lim<sub>x→x<sub>0</sub></sub> [f(x) − f(x<sub>0</sub>)]/(x − x<sub>0</sub>)。左导数 f′<sub>−</sub>(x<sub>0</sub>)、右导数 f′<sub>+</sub>(x<sub>0</sub>) 都存在且相等 ⇔ 可导。"),
              ("几何意义", "f′(x<sub>0</sub>) 是曲线 y = f(x) 在 (x<sub>0</sub>, f(x<sub>0</sub>)) 处切线斜率：切线 y − f(x<sub>0</sub>) = f′(x<sub>0</sub>)(x − x<sub>0</sub>)；法线 y − f(x<sub>0</sub>) = −" + fr("1", "f′(x<sub>0</sub>)") + "(x − x<sub>0</sub>)（f′(x<sub>0</sub>) ≠ 0）。"),
              ("可导与连续", "可导 ⇒ 连续；连续不一定可导（|x| 在 x = 0 处连续但不可导）。所以「连续」是可导的<b>必要不充分</b>条件（期中判 2 ×、选 2 B）。"),
              ("用定义求导的三种场合", "① 分段函数在分界点；② 含绝对值、根号的尖点；③ 抽象函数 f′(x<sub>0</sub>) 的极限变形。例：lim<sub>h→0</sub> [f(x<sub>0</sub>+2h) − f(x<sub>0</sub>−h)]/h = 2f′(x<sub>0</sub>) + f′(x<sub>0</sub>) = 3f′(x<sub>0</sub>)。"),
              ("分段函数可导的判定", "先判连续（左右极限 = 函数值），再用定义分别算左右导数，二者相等才可导。期中选 3：f(x) = {e<sup>x</sup> − 1, x ≥ 0；x² − x, x &lt; 0}，f′<sub>+</sub>(0) = 1、f′<sub>−</sub>(0) = −1 ⇒ 连续但不可导（C）。"),
              ("奇偶性、周期性与导数", "可导奇函数的导数是偶函数，可导偶函数的导数是奇函数；周期函数的导数仍是同周期的周期函数。"),
          ]))

    s2 = ('<div class="sect-h" id="ch2-s2">第二节 函数的求导法则<span class="pgx">2.2 · 6 条</span></div>\n'
          + kpt("ch2-s2", [
              ("四则求导", "(u ± v)′ = u′ ± v′；(uv)′ = u′v + uv′；(" + fr("u", "v") + ")′ = " + fr("u′v − uv′", "v²") + "（v ≠ 0）；(Cu)′ = Cu′。"),
              ("基本导数表（必背）", "(C)′ = 0；(x<sup>μ</sup>)′ = μx<sup>μ−1</sup>；(a<sup>x</sup>)′ = a<sup>x</sup> ln a；(e<sup>x</sup>)′ = e<sup>x</sup>；(log<sub>a</sub>x)′ = 1/(x ln a)；(ln x)′ = 1/x；(sin x)′ = cos x；(cos x)′ = −sin x；(tan x)′ = sec²x；(cot x)′ = −csc²x；(sec x)′ = sec x tan x；(csc x)′ = −csc x cot x。"),
              ("反三角与反函数", "(arcsin x)′ = 1/√(1 − x²)；(arccos x)′ = −1/√(1 − x²)；(arctan x)′ = 1/(1 + x²)；(arccot x)′ = −1/(1 + x²)。反函数求导：dy/dx = 1/(dx/dy)。"),
              ("复合函数链式法则", "y = f(u)、u = g(x) ⇒ dy/dx = f′(u)·g′(x)，由外向内逐层求导再相乘。期中选 4：y = ln(1 + sin x²) ⇒ y′ = " + fr("2x cos x²", "1 + sin x²") + "（A）。"),
              ("先化简再求导", "根式有理化、假分式拆分、对数恒等式化简之后再求导。例：y = 1/(√(x + 1) + √(x − 1)) 先有理化成 (√(x + 1) − √(x − 1))/2。"),
              ("三个易错点", "(ln|x|)′ = 1/x（x ≠ 0）；(sin²x)′ = 2 sin x cos x（内层 cos x 别漏）；三项乘积 (uvw)′ = u′vw + uv′w + uvw′，逐项只导一个。"),
          ]))

    s3 = ('<div class="sect-h" id="ch2-s3">第三节 高阶导数<span class="pgx">2.3 · 6 条</span></div>\n'
          + kpt("ch2-s3", [
              ("高阶导数的定义", "f″(x) = (f′(x))′，记 y″、f″(x)、d²y/dx²；n 阶导数记 y<sup>(n)</sup> 或 f<sup>(n)</sup>(x)。求 n 阶导就是连续求导 n 次（低阶）或找规律（高阶）。"),
              ("四个必背的 n 阶导", '(e<sup>ax</sup>)<sup>(n)</sup> = a<sup>n</sup>e<sup>ax</sup>；(sin x)<sup>(n)</sup> = sin(x + nπ/2)；(cos x)<sup>(n)</sup> = cos(x + nπ/2)；(ln(1 + x))<sup>(n)</sup> = (−1)<sup>n−1</sup>' + fr("(n−1)!", "(1+x)<sup>n</sup>") + '；(1/(1+x))<sup>(n)</sup> = (−1)<sup>n</sup> n!/(1+x)<sup>n+1</sup>。'),
              ("多项式", "(x<sup>n</sup>)<sup>(n)</sup> = n!，(x<sup>n</sup>)<sup>(n+1)</sup> = 0；次数低于 n 的多项式 n 阶导为 0。"),
              ("莱布尼茨公式（了解）", "(uv)<sup>(n)</sup> = Σ<sub>k=0..n</sub> C<sub>n</sub><sup>k</sup> u<sup>(k)</sup>v<sup>(n−k)</sup>。当一个因子是低次多项式（如 x²e<sup>2x</sup>）时只保留 k = 0, 1, 2 三项，是求高阶导的快捷方式。"),
              ("与参数方程的联系", "参数方程的二阶导 d²y/dx² 就是对一阶导再求一次导（对 t 求），再除以 x′(t)，见 2.4 节与例 1。"),
              ("计算策略", "能化简先化简；指数/三角函数平移用公式；乘积有一个多项式因子用莱布尼茨；分式用部分分式或改写 (1+x)<sup>−1</sup> 型。"),
          ]))

    s4 = ('<div class="sect-h" id="ch2-s4">第四节 隐函数及由参数方程所确定的函数的导数<span class="pgx">2.4 · 6 条</span></div>\n'
          + kpt("ch2-s4", [
              ("隐函数求导", "方程 F(x, y) = 0 两边对 x 求导，把 y 看成 y(x)：遇到 y 的项乘 y′，遇到 xy 这类乘积用乘法法则。解出 y′ 即可。期中填 5：x² + xy + y² = 3 ⇒ 2x + y + xy′ + 2yy′ = 0 ⇒ y′ = −" + fr("2x + y", "x + 2y") + "。"),
              ("对数求导法", "适用于幂指函数 u<sup>v</sup>、多个因子的乘积 / 商 / 根式：两边取 ln 化成加减，再对 x 求导，最后回代 y。"),
              ("幂指函数的导数", "y = u(x)<sup>v(x)</sup> ⇒ y′ = y[v′ ln u + v·u′/u]。期中填 4：y = (2 + cos x)<sup>x</sup> ⇒ y′ = (2 + cos x)<sup>x</sup>[ln(2 + cos x) − " + fr("x sin x", "2 + cos x") + "]。"),
              ("参数方程一阶导", "x = φ(t)、y = ψ(t) 可导且 φ′(t) ≠ 0 ⇒ " + fr("dy", "dx") + " = " + fr("ψ′(t)", "φ′(t)") + "。"),
              ("参数方程二阶导", fr("d²y", "dx²") + " = " + fr("d/dt", "dx/dt") + "(" + fr("ψ′(t)", "φ′(t)") + ") = " + fr("ψ″(t)φ′(t) − ψ′(t)φ″(t)", "[φ′(t)]³") + "。期中计算 1：x = t − sin t，y = 1 − cos t ⇒ dy/dx = sin t/(1 − cos t)，d²y/dx² = −1/(1 − cos t)²。"),
              ("最常见的错", "把 d²y/dx² 写成 y″(t)/x″(t)（错！）；求完一阶导对 t 求导后忘记再除以 x′(t)。正确流程只有一条：<b>d/dt（一阶导）÷ x′(t)</b>。"),
          ]))

    s5 = ('<div class="sect-h" id="ch2-s5">第五节 函数的微分<span class="pgx">2.5 · 6 条</span></div>\n'
          + kpt("ch2-s5", [
              ("微分定义", "Δy = AΔx + o(Δx)（A 与 Δx 无关）⇒ f 在 x<sub>0</sub> 可微，dy = AΔx = f′(x<sub>0</sub>)dx。一元函数可微 ⇔ 可导。"),
              ("几何意义", "dy 是切线纵坐标的增量，Δy 是曲线纵坐标的增量；Δy = dy + o(Δx)，|Δx| 很小时 Δy ≈ dy（以直代曲）。"),
              ("一阶微分形式不变性", "无论 u 是自变量还是中间变量，dy = f′(u)du 都成立。对隐式方程可以整体求微分：d(y sin x) − d(cos(x − y)) = 0 直接解出 dy（例 9）。"),
              ("微分运算法则", "d(u ± v) = du ± dv；d(uv) = v du + u dv；d(u/v) = (v du − u dv)/v²；与求导法则一一对应。"),
              ("近似计算", "f(x<sub>0</sub> + Δx) ≈ f(x<sub>0</sub>) + f′(x<sub>0</sub>)Δx；常用：e<sup>x</sup> ≈ 1 + x，ln(1 + x) ≈ x，sin x ≈ x，(1 + x)<sup>α</sup> ≈ 1 + αx（|x| 很小）。"),
              ("答题规范", "求 dy 的答案必须写成「dy = … dx」。期中填 4 的答案是 2<sup>π/2</sup>(ln 2 − π/4)dx，漏掉 dx 不得分。"),
          ]))

    m2 = mod("M2", "逐节知识点", "按课件节次 · 定义 / 条件 / 公式 / 套路", s1 + s2 + s3 + s4 + s5)

    egs = (
        eg(1, '已知曲线由参数方程 x = t − sin t，y = 1 − cos t（0 &lt; t &lt; 2π）确定，求 ' + fr("dy", "dx") + ' 和 ' + fr("d²y", "dx²") + '。<span class="qz-tag">期中计算 1 · 10 分</span>',
           '求导：' + fr("dx", "dt") + ' = 1 − cos t ≠ 0（0 &lt; t &lt; 2π），' + fr("dy", "dt") + ' = sin t。<br>一阶：' + fr("dy", "dx") + ' = ' + fr("dy/dt", "dx/dt") + ' = ' + fr("sin t", "1 − cos t") + '。<br>二阶：' + fr("d²y", "dx²") + ' = ' + fr("d", "dx") + '(' + fr("sin t", "1 − cos t") + ') = ' + fr(fr("cos t(1 − cos t) − sin²t", "(1 − cos t)²"), "1 − cos t") + '<br>= ' + fr("cos t − 1", "(1 − cos t)³") + ' = <b>−' + fr("1", "(1 − cos t)²") + '</b>。',
           '二阶导的格式分最多：必须写「对 t 求导 ÷ (dx/dt)」。也可先化成一阶导 = cot(t/2) 再求导，结果一样但更快。', "期中真题"),
        eg(2, '设 y = (2 + cos x)<sup>x</sup>，求 dy|<sub>x=π/2</sub>。<span class="qz-tag">期中填 4</span>',
           '两边取对数：ln y = x ln(2 + cos x)。<br>对 x 求导：' + fr("y′", "y") + ' = ln(2 + cos x) − ' + fr("x sin x", "2 + cos x") + '，<br>所以 y′ = (2 + cos x)<sup>x</sup>[ln(2 + cos x) − ' + fr("x sin x", "2 + cos x") + ']。<br>代入 x = ' + fr("π", "2") + '：cos = 0，sin = 1，y = 2<sup>π/2</sup>，y′ = 2<sup>π/2</sup>(ln 2 − ' + fr("π", "4") + ')。<br>故 dy = <b>2<sup>π/2</sup>(ln 2 − ' + fr("π", "4") + ')dx</b>。',
           '幂指函数一步都不能省：取对数 → 隐式求导 → 回代 y → 最后乘 dx。答案是 dy，不是 y′。', "期中真题"),
        eg(3, '设 y = y(x) 由 x² + xy + y² = 3 确定，求 ' + fr("dy", "dx") + '。<span class="qz-tag">期中填 5</span>',
           '两边对 x 求导（y 是 x 的函数）：<br>2x + (y + xy′) + 2yy′ = 0<br>⇒ (x + 2y)y′ = −(2x + y)<br>⇒ y′ = <b>−' + fr("2x + y", "x + 2y") + '</b>（x + 2y ≠ 0 处）。',
           'xy 的导数是 y + xy′（乘积法则），y² 的导数是 2yy′（链式），这两处是唯一易错点。', "期中真题"),
        eg(4, '设 f(x) = {e<sup>x</sup> − 1, x ≥ 0；x² − x, x &lt; 0}，判断 f 在 x = 0 处（ ）。<br>(A) 间断且不可导　(B) 连续且可导　(C) 连续但不可导　(D) 可导但不连续<span class="qz-tag">期中选 3</span>',
           '连续：f(0) = e<sup>0</sup> − 1 = 0；右极限 lim<sub>x→0<sup>+</sup></sub>(e<sup>x</sup> − 1) = 0；左极限 lim<sub>x→0<sup>−</sup></sub>(x² − x) = 0。三者相等 ⇒ 连续。<br>右导数：lim<sub>x→0<sup>+</sup></sub> ' + fr("(e<sup>x</sup> − 1) − 0", "x") + ' = 1；<br>左导数：lim<sub>x→0<sup>−</sup></sub> ' + fr("(x² − x) − 0", "x") + ' = lim<sub>x→0<sup>−</sup></sub>(x − 1) = −1。<br>左右导数不等 ⇒ 不可导。选 <b>(C)</b>。',
           '分段点可导三步：先算函数值与左右极限（连续），再用定义算左右导数；不能用求导公式直接代。', "期中真题"),
        eg(5, '设 y = ln(1 + sin x²)，求 y′。<span class="qz-tag">期中选 4</span>',
           '由外向内三层：ln u → u = 1 + sin v → v = x²。<br>y′ = ' + fr("1", "1 + sin x²") + ' · cos x² · 2x = <b>' + fr("2x cos x²", "1 + sin x²") + '</b>（选 A）。',
           '链式法则每一层都要乘：最内层 x² 的导数是 2x，最容易被漏掉。', "期中真题"),
        eg(6, '设 f′(x<sub>0</sub>) 存在，求 ' + lm("h→0") + ' ' + fr("f(x<sub>0</sub> + 2h) − f(x<sub>0</sub> − h)", "h") + '。',
           '拆成两段凑定义：<br>原式 = lim ' + fr("f(x<sub>0</sub> + 2h) − f(x<sub>0</sub>)", "2h") + '·2 + lim ' + fr("f(x<sub>0</sub>) − f(x<sub>0</sub> − h)", "h") + '<br>= 2f′(x<sub>0</sub>) + lim ' + fr("f(x<sub>0</sub> − h) − f(x<sub>0</sub>)", "−h") + ' = 2f′(x<sub>0</sub>) + f′(x<sub>0</sub>) = <b>3f′(x<sub>0</sub>)</b>。',
           '增量的系数要配对：+2h 配 2，−h 配 +1（因为差商分子是 f(x<sub>0</sub>) − f(x<sub>0</sub>−h)）。', "导数定义"),
        eg(7, '设 y = x<sup>sin x</sup>（x &gt; 0），求 y′。',
           '两边取对数：ln y = sin x · ln x。<br>求导：' + fr("y′", "y") + ' = cos x · ln x + ' + fr("sin x", "x") + '。<br>回代：y′ = <b>x<sup>sin x</sup>(cos x ln x + ' + fr("sin x", "x") + ')</b>。',
           '底数和指数都含 x：既不是幂函数也不是指数函数，必须取对数（或写 e<sup>sin x ln x</sup>）。', "对数求导"),
        eg(8, '求曲线 y = x² 的经过点 (0, −4) 的切线方程。',
           '点 (0, −4) 不在曲线上，先设切点 (a, a²)：斜率 k = 2a，切线 y − a² = 2a(x − a)。<br>代入 (0, −4)：−4 − a² = −2a² ⇒ a² = 4 ⇒ a = ±2。<br>a = 2：y − 4 = 4(x − 2) ⇒ <b>y = 4x − 4</b>；a = −2：y − 4 = −4(x + 2) ⇒ <b>y = −4x − 4</b>。',
           '「在点 P 处的切线」P 是切点；「过点 P 的切线」P 不一定在曲线上，必须设切点，通常有两条。', "切线"),
        eg(9, '设 y sin x − cos(x − y) = 0，求 dy。',
           '整体求微分（一阶微分形式不变性）：<br>d(y sin x) = sin x dy + y cos x dx；d(cos(x − y)) = −sin(x − y)(dx − dy)。<br>代入并整理：<br>[sin x − sin(x − y)]dy + [y cos x + sin(x − y)]dx = 0<br>⇒ dy = <b>−' + fr("y cos x + sin(x − y)", "sin x − sin(x − y)") + ' dx</b>。',
           'd(cos(x − y)) 里 (x − y) 是内层，微分是 dx − dy，符号最容易错；整理时把 dy 和 dx 分别归拢。', "隐式微分"),
    )

    m3 = mod("M3", "典型例题", "先点「遮住解答」自己做，再展开对照", egs)

    m4 = mod("M4", "易错点与对点自测", "扣分常从这里开始；自测先做再展开",
             '<div class="sect-h">易错清单<span class="pgx">按期中/小测失分点整理</span></div>'
             + pit([
                 "<b>参数方程二阶导</b>不是 y″(t)/x″(t)：先对一阶导（t 的函数）求导，再除以 x′(t)。",
                 "<b>求 dy 必须写 dx。</b>dy = y′dx 是微分，y′ 只是导数；Δy = dy + o(Δx)，两者不相等。",
                 "<b>隐函数求导时 y 是 x 的函数：</b>(xy)′ = y + xy′，(y²)′ = 2yy′；幂指函数 u<sup>v</sup> 先取对数。",
                 "<b>分段点可导性必须用定义</b>：先看连续，再算左右导数；「可导 ⇒ 连续」反之不成立。",
                 "<b>导数定义题的增量要配对</b>：[f(x<sub>0</sub>+2h) − f(x<sub>0</sub>−h)]/h → 3f′(x<sub>0</sub>)，不是 1f′ 也不是 2f′。",
                 "<b>(ln|x|)′ = 1/x；复合最内层别漏</b>：ln(1 + sin x²) 的最内层导数是 2x。",
                 "<b>切线问题分清「在点」与「过点」：</b>过点要设切点，通常解出两条切线。",
             ])
             + '<div class="sect-h">对点自测<span class="pgx">4 题 · 先动笔再展开</span></div>'
             + exset([
                 ('求 y = ln cos(e<sup>x</sup>) 的导数 y′。',
                  '由外向内：ln u → u = cos v → v = e<sup>x</sup>。<br>y′ = ' + fr("1", "cos(e<sup>x</sup>)") + '·(−sin(e<sup>x</sup>))·e<sup>x</sup> = <b>−e<sup>x</sup> tan(e<sup>x</sup>)</b>。',
                  '三层链式，最内层 e<sup>x</sup> 的导数还是 e<sup>x</sup>；把 1/cos 写成 sec 也可以。'),
                 ('设 y = y(x) 由 e<sup>y</sup> + xy − e = 0 确定，求 y′(0)。',
                  'x = 0 时 e<sup>y</sup> = e ⇒ y = 1。<br>两边对 x 求导：e<sup>y</sup>y′ + y + xy′ = 0。<br>代入 (0, 1)：e·y′(0) + 1 + 0 = 0 ⇒ y′(0) = <b>−1/e</b>。',
                  '先代 x = 0 求出切点对应的 y 值，再代进导数方程，比解出一般 y′ 快得多。'),
                 ('求参数方程 x = t²，y = t³（t ≠ 0）确定的函数的 ' + fr("dy", "dx") + ' 与 ' + fr("d²y", "dx²") + '。',
                  'dy/dx = (3t²)/(2t) = 3t/2。<br>d²y/dx² = ' + fr("d/dt (3t/2)", "dx/dt") + ' = ' + fr("3/2", "2t") + ' = <b>3/(4t)</b>。',
                  '二阶导的答案仍是 t 的函数；验证：与公式 [y″x′ − y′x″]/(x′)³ = (6t·2t − 3t²·2)/(2t)³ = 6t²/8t³ = 3/(4t) 一致。'),
                 ('求曲线 y = x³ 在点 (1, 1) 处的切线方程。',
                  'y′ = 3x²，在 x = 1 处 k = 3。<br>切线：y − 1 = 3(x − 1)，即 <b>y = 3x − 2</b>。',
                  '点在曲线上，直接代；若改成「过点 (1, 1) 的切线」且该点不在曲线上，就要设切点。'),
             ]))

    inner = lead + m1 + m2 + m3 + m4
    return '<section class="unit mth" id="ch2" data-unit="ch2" data-title="导数与微分">\n' + head + "\n" + qk + "\n" + inner + "\n</section>"
