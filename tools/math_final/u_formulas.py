# -*- coding: utf-8 -*-
"""必背速查：8 组表 + 搜索 + 遮住右列自测。"""
from common import mod, unit_head, memo_table, fxgrp, fr, lm, fm


def build():
    head = unit_head("F", "必背速查", "8 组表 · 可遮住自测",
                     "等价无穷小 / 重要极限 / 导数表 / 积分表 / 定积分结论 / 中值定理与辅助函数 / 易混概念 / 求极限方法清单", "formulas")

    lead = ('<p class="lead">考前最后看的一页。右列是可以「遮住」的：点上面的「遮住右列自测」，'
            '右列公式会变模糊，鼠标移到某一行再显示——先在心里默写，再核对。也可以直接搜关键词（tan、arcsin、分部、偶倍奇零…）。</p>')

    g1 = fxgrp("fx-g1", "G1　等价无穷小（x → 0）", "乘除因子可直接换；加减先化乘积",
               memo_table([
                   ("sin x，tan x，arcsin x，arctan x", "都 ~ x"),
                   ("ln(1 + x)", "~ x"),
                   ("e<sup>x</sup> − 1", "~ x"),
                   ("a<sup>x</sup> − 1", "~ x ln a"),
                   ("1 − cos x", "~ " + fr("x²", "2") + "；1 − cos 2x ~ 2x²"),
                   ("(1 + x)<sup>α</sup> − 1", "~ αx；√(1 + x²) − 1 ~ x²/2；(1 + x²)<sup>1/3</sup> − 1 ~ x²/3"),
                   ("tan x − x", "~ " + fr("x³", "3") + "（期中填 3 用到）"),
                   ("x − sin x", "~ " + fr("x³", "6")),
                   ("tan x − sin x", "~ " + fr("x³", "2") + "（提公因式：tan x(1 − cos x)）"),
                   ("x − ln(1 + x)", "~ " + fr("x²", "2")),
                   ("替换原则", "乘除直接换；加减先提公因式 / 通分 / 有理化；β = o(α) 时 α ± β ~ α"),
               ]))

    g2 = fxgrp("fx-g2", "G2　两个重要极限与 1<sup>∞</sup> 型", "先认型，再套公式",
               memo_table([
                   ("第一个重要极限", lm("x→0") + " " + fr("sin x", "x") + " = 1；由此 tan x/x → 1，arcsin x/x → 1，" + fr("1 − cos x", "x²") + " → " + fr("1", "2")),
                   ("第二个重要极限", lm("x→∞") + " (1 + " + fr("1", "x") + ")<sup>x</sup> = e；" + lm("x→0") + " (1 + x)<sup>1/x</sup> = e"),
                   ("推广形式", "lim(1 + φ)<sup>1/φ</sup> = e（φ → 0）；lim(1 + 1/φ)<sup>φ</sup> = e（φ → ∞）"),
                   ("1<sup>∞</sup> 速算", "u → 1、v → ∞ 时：lim u<sup>v</sup> = e<sup>lim v(u − 1)</sup> = e<sup>lim v ln u</sup>"),
                   ("三组必会结果", "lim(1 + 3/(2n+1))<sup>2n</sup> = e³；lim(cos 2x)<sup>1/x²</sup> = e<sup>−2</sup>；lim((x² + 1)/(x² − 1))<sup>x²</sup> = e²"),
                   ("夹逼准则", "g ≤ f ≤ h 且 lim g = lim h = A ⇒ lim f = A；n 项和先放缩分母，再乘项数 n"),
                   ("单调有界准则", "单调增有上界 / 单调减有下界 ⇒ 收敛；递推数列：证有界 → 证单调 → 设极限 A 解方程"),
               ]))

    g3 = fxgrp("fx-g3", "G3　导数公式与求导法则", "基本导数表必须默写",
               memo_table([
                   ("常数与幂", "(C)′ = 0；(x<sup>μ</sup>)′ = μx<sup>μ−1</sup>"),
                   ("指数", "(a<sup>x</sup>)′ = a<sup>x</sup> ln a；(e<sup>x</sup>)′ = e<sup>x</sup>"),
                   ("对数", "(log<sub>a</sub>x)′ = 1/(x ln a)；(ln x)′ = 1/x；(ln|x|)′ = 1/x（x ≠ 0）"),
                   ("三角", "(sin x)′ = cos x；(cos x)′ = −sin x；(tan x)′ = sec²x；(cot x)′ = −csc²x；(sec x)′ = sec x tan x；(csc x)′ = −csc x cot x"),
                   ("反三角", "(arcsin x)′ = 1/√(1 − x²)；(arccos x)′ = −1/√(1 − x²)；(arctan x)′ = 1/(1 + x²)；(arccot x)′ = −1/(1 + x²)"),
                   ("四则", "(u ± v)′ = u′ ± v′；(uv)′ = u′v + uv′；(" + fr("u", "v") + ")′ = " + fr("u′v − uv′", "v²")),
                   ("复合与反函数", "[f(g(x))]′ = f′(g(x))·g′(x)；dy/dx = 1/(dx/dy)"),
                   ("隐函数与幂指", "F(x, y) = 0 两边对 x 求导（y 看作 y(x)）；y = u<sup>v</sup> ⇒ y′ = y(v′ ln u + v·u′/u)"),
                   ("参数方程", fr("dy", "dx") + " = " + fr("y′(t)", "x′(t)") + "；" + fr("d²y", "dx²") + " = " + fr("y″x′ − y′x″", "(x′)³") + " = " + fr("d/dt(y′/x′)", "x′(t)")),
                   ("高阶导", "(e<sup>ax</sup>)<sup>(n)</sup> = a<sup>n</sup>e<sup>ax</sup>；(sin x)<sup>(n)</sup> = sin(x + nπ/2)；(cos x)<sup>(n)</sup> = cos(x + nπ/2)；(ln(1 + x))<sup>(n)</sup> = (−1)<sup>n−1</sup>" + fr("(n − 1)!", "(1 + x)<sup>n</sup>")),
                   ("莱布尼茨（了解）", "(uv)<sup>(n)</sup> = Σ C<sub>n</sub><sup>k</sup> u<sup>(k)</sup>v<sup>(n−k)</sup>；一个因子为 x² 时只留前三项"),
                   ("微分与近似", "dy = f′(x)dx；Δy = dy + o(Δx)；f(x<sub>0</sub> + Δx) ≈ f(x<sub>0</sub>) + f′(x<sub>0</sub>)Δx"),
               ]))

    g4 = fxgrp("fx-g4", "G4　积分公式与技巧", "基本表 + 扩展表 + 凑微分 + 分部",
               memo_table([
                   ("幂与常数", "∫k dx = kx + C；∫x<sup>μ</sup>dx = " + fr("x<sup>μ+1</sup>", "μ + 1") + " + C（μ ≠ −1）；∫" + fr("dx", "x") + " = ln|x| + C"),
                   ("指数", "∫e<sup>x</sup>dx = e<sup>x</sup> + C；∫a<sup>x</sup>dx = " + fr("a<sup>x</sup>", "ln a") + " + C"),
                   ("三角", "∫sin x dx = −cos x + C；∫cos x dx = sin x + C；∫sec²x dx = tan x + C；∫csc²x dx = −cot x + C；∫sec x tan x dx = sec x + C；∫csc x cot x dx = −csc x + C"),
                   ("反三角型", "∫" + fr("dx", "1 + x²") + " = arctan x + C；∫" + fr("dx", "√(1 − x²)") + " = arcsin x + C"),
                   ("扩展", "∫tan x dx = −ln|cos x| + C；∫cot x dx = ln|sin x| + C；∫sec x dx = ln|sec x + tan x| + C；∫csc x dx = ln|csc x − cot x| + C"),
                   ("含 a 的公式", "∫" + fr("dx", "a² + x²") + " = " + fr("1", "a") + "arctan" + fr("x", "a") + " + C；∫" + fr("dx", "√(a² − x²)") + " = arcsin" + fr("x", "a") + " + C；∫" + fr("dx", "x² − a²") + " = " + fr("1", "2a") + "ln|" + fr("x − a", "x + a") + "| + C；∫" + fr("dx", "√(x² ± a²)") + " = ln|x + √(x² ± a²)| + C"),
                   ("常用凑微分", "x dx = ½d(x²)；x²dx = ⅓d(x³)；dx/x = d ln|x|；dx/x² = −d(1/x)；dx/√x = 2d√x；e<sup>x</sup>dx = de<sup>x</sup>；cos x dx = d sin x；sec²x dx = d tan x；dx/(1+x²) = d arctan x"),
                   ("分部积分", "∫u dv = uv − ∫v du；「反对幂三指」：反三角、对数、幂、三角、指数，前者为 u、后者为 dv"),
                   ("三个常用结果", "∫x ln x dx = ½x²ln x − ¼x² + C；∫x arctan x dx = ½(x² + 1)arctan x − x/2 + C；∫e<sup>x</sup>sin x dx = ½e<sup>x</sup>(sin x − cos x) + C；∫ln x dx = x ln x − x + C"),
                   ("三角代换", "√(a² − x²)：x = a sin t；√(a² + x²)：x = a tan t；√(x² − a²)：x = a sec t；最后画直角三角形回代"),
                   ("抽象函数", "已知 f 的一个原函数是 F(x)：∫x f′(x)dx = x f(x) − F(x) + C（不要先求 f′）"),
               ]))

    g5 = fxgrp("fx-g5", "G5　定积分核心结论", "数，不是函数：不带 +C",
               memo_table([
                   ("牛顿–莱布尼茨", "f ∈ C[a, b]，F′ = f ⇒ ∫<sub>a</sub><sup>b</sup>f(x)dx = F(b) − F(a) = [F(x)]<sub>a</sub><sup>b</sup>"),
                   ("变限求导", fr("d", "dx") + "∫<sub>a</sub><sup>φ(x)</sup>f(t)dt = f(φ(x))φ′(x)；∫<sub>ψ(x)</sub><sup>φ(x)</sup> 求导 = f(φ)φ′ − f(ψ)ψ′；∫<sub>x</sub><sup>b</sup> 求导 = −f(x)"),
                   ("换元必换限", "x = φ(t)，φ(α) = a、φ(β) = b ⇒ ∫<sub>a</sub><sup>b</sup>f(x)dx = ∫<sub>α</sub><sup>β</sup>f(φ(t))φ′(t)dt；算完不回代"),
                   ("配元不换限", "∫f(φ(x))φ′(x)dx = ∫f(φ(x))dφ(x)，上下限仍是 x 的值"),
                   ("偶倍奇零", "f 为偶：∫<sub>−a</sub><sup>a</sup>f = 2∫<sub>0</sub><sup>a</sup>f；f 为奇：∫<sub>−a</sub><sup>a</sup>f = 0"),
                   ("周期函数", "f 以 T 为周期 ⇒ ∫<sub>a</sub><sup>a+T</sup>f = ∫<sub>0</sub><sup>T</sup>f"),
                   ("定积分分部", "∫<sub>a</sub><sup>b</sup>u v′dx = [uv]<sub>a</sub><sup>b</sup> − ∫<sub>a</sub><sup>b</sup>u′v dx"),
                   ("估值与绝对值", "m(b − a) ≤ ∫<sub>a</sub><sup>b</sup>f dx ≤ M(b − a)（a &lt; b）；|∫<sub>a</sub><sup>b</sup>f| ≤ ∫<sub>a</sub><sup>b</sup>|f|"),
                   ("积分中值定理", "f ∈ C[a, b] ⇒ ∃ξ ∈ [a, b]，∫<sub>a</sub><sup>b</sup>f(x)dx = f(ξ)(b − a)"),
                   ("和式极限", lm("n→∞") + " " + fr("1", "n") + " Σ<sub>i=1..n</sub> f(" + fr("i", "n") + ") = ∫<sub>0</sub><sup>1</sup>f(x)dx；例 lim " + fr("Σ i<sup>p</sup>", "n<sup>p+1</sup>") + " = " + fr("1", "p + 1")),
                   ("常用值", "∫<sub>0</sub><sup>π</sup>sin x dx = 2；∫<sub>0</sub><sup>2π</sup>|sin x|dx = 4；∫<sub>0</sub><sup>a</sup>√(a² − x²)dx = πa²/4；∫<sub>0</sub><sup>π/2</sup>cos⁵x sin x dx = 1/6"),
               ]))

    g6 = fxgrp("fx-g6", "G6　中值定理与辅助函数", "先写条件，再写结论",
               memo_table([
                   ("费马引理", "f 在 x<sub>0</sub> 可导且取极值 ⇒ f′(x<sub>0</sub>) = 0"),
                   ("罗尔定理", "f ∈ C[a, b]、在 (a, b) 可导、f(a) = f(b) ⇒ ∃ξ ∈ (a, b)，f′(ξ) = 0"),
                   ("拉格朗日中值定理", "f ∈ C[a, b]、在 (a, b) 可导 ⇒ ∃ξ ∈ (a, b)，f(b) − f(a) = f′(ξ)(b − a)"),
                   ("柯西中值定理", "f、g ∈ C[a, b]∩D(a, b)，g′ ≠ 0 ⇒ " + fr("f(b) − f(a)", "g(b) − g(a)") + " = " + fr("f′(ξ)", "g′(ξ)")),
                   ("辅助函数 ①", "结论形如 f′(ξ) + g′(ξ)f(ξ) = 0 ⇒ 令 F(x) = f(x)e<sup>g(x)</sup>"),
                   ("辅助函数 ②", "结论形如 ξf′(ξ) + n f(ξ) = 0 ⇒ 令 F(x) = x<sup>n</sup>f(x)"),
                   ("辅助函数 ③", "结论形如 f′(ξ) = 2ξ[f(1) − f(0)] ⇒ 令 F(x) = f(x) − x²[f(1) − f(0)]"),
                   ("辅助函数 ④", "结论形如 f′g − fg′ = 0 ⇒ 令 F(x) = " + fr("f(x)", "g(x)")),
                   ("双中值 / 分区间", "结论含 ξ、η 或 1/2 这类分点 ⇒ 分段各用一次拉格朗日，再相加 / 相减消中间项"),
                   ("两个推论", "区间上 f′ ≡ 0 ⇒ f 为常数；f′ = g′ ⇒ f = g + C（证恒等式用）"),
                   ("零点定理 + 单调", "证「有且仅有」：零点定理管存在，单调性（f′ 不变号）管唯一"),
               ]))

    g7 = fxgrp("fx-g7", "G7　易混概念对照", "选择题最爱考",
               memo_table([
                   ("可导 vs 连续", "可导 ⇒ 连续；连续 ⇏ 可导（|x| 在 0）。可导是连续的充分条件，连续是可导的必要条件"),
                   ("驻点 vs 极值点", "f′(x<sub>0</sub>) = 0 是极值的必要不充分条件（x³ 在 0）；极值点也可能不可导（|x| 在 0）"),
                   ("极值 vs 最值", "极值是局部概念；闭区间最值在驻点、不可导点、端点中比较函数值"),
                   ("拐点 vs 驻点", "拐点看 f″ 两侧变号，写成坐标 (x<sub>0</sub>, f(x<sub>0</sub>))；驻点看 f′ = 0"),
                   ("凹 vs 凸", "按课件口径：f″ &gt; 0 为凹（向上弯），f″ &lt; 0 为凸（向下弯）；答卷写「凹区间 / 凸区间」"),
                   ("不定积分 vs 定积分", "不定积分是原函数族 F(x) + C（带 +C）；定积分是一个数 F(b) − F(a)（不带 C）"),
                   ("无穷小 vs 无穷大 vs 无界", "无穷小：极限为 0 的变量；无穷大：|f| &gt; M；无界不一定是无穷大（x sin x）"),
                   ("第一类 vs 第二类间断点", "第一类：左右极限都存在（可去 / 跳跃）；第二类：至少一侧不存在（无穷 / 振荡）"),
                   ("∫<sub>a</sub><sup>b</sup>f 与面积", "定积分是代数和（上正下负）；面积 = ∫<sub>a</sub><sup>b</sup>|f|（∫<sub>0</sub><sup>2π</sup>sin x dx = 0，面积 = 4）"),
                   ("导数 vs 微分", "导数 f′(x) 是一个数/函数；微分 dy = f′(x)dx 是一个线性增量，Δy = dy + o(Δx)"),
               ]))

    g8 = fxgrp("fx-g8", "G8　求极限方法清单", "拿到极限题先问：它是什么型？",
               memo_table([
                   ("第一步：认型", "0/0、∞/∞、0·∞、∞−∞、1<sup>∞</sup>、0<sup>0</sup>、∞<sup>0</sup>；先代入看是不是未定式"),
                   ("0/0 含 sin / tan / ln / √", "等价无穷小优先；化到最简后再洛必达"),
                   ("根式差", "有理化；x → ∞ 时上下同除最高次幂（注意 √(x²) = |x|）"),
                   ("1<sup>∞</sup>", "写成 (1 + u)<sup>v</sup>，原式 = e<sup>lim v(u − 1)</sup>；或取对数 e<sup>lim v ln u</sup>"),
                   ("0·∞", "取倒数放分母化成 0/0 或 ∞/∞；能先等价替换就先换"),
                   ("∞ − ∞", "通分 / 有理化 / 提公因式"),
                   ("0<sup>0</sup>、∞<sup>0</sup>", "取对数：y = e<sup>v ln u</sup>，先算指数上的 0·∞"),
                   ("n 项和", "夹逼（放缩分母、乘 n）或和式极限转定积分"),
                   ("递推数列", "单调有界 ⇒ 设极限 A 代入递推式解方程"),
                   ("抽象函数 f 的极限", "凑导数定义（增量配对）或洛必达（已知 f 可导时）"),
                   ("洛必达注意", "每求一次导都验型与化简；lim f′/g′ 不存在时失效，换方法"),
                   ("口诀", "能等价不等价是吃亏，能化简不化简是绕远；每一步都写清依据"),
               ]))

    body = (
        lead
        + '<div class="mf-tools">'
        + '<input id="mfMemoQ" type="search" placeholder="搜公式：tan、arcsin、分部、偶倍奇零…" autocomplete="off" aria-label="搜索公式">'
        + '<span class="cnt" id="mfMemoMeta">共 0 条</span>'
        + '<button class="qz-btn" id="mfMemoClear" type="button" hidden>清空</button>'
        + '<button class="qz-btn" id="mfVeilBtn" type="button" aria-pressed="false">遮住右列自测</button>'
        + "</div>"
        + '<p class="mf-memo-tip">「遮住右列自测」会把左列考点与右列公式一起模糊掉；鼠标移到某一行（或点一下该格）就会显示。先默写，再核对。</p>'
        + '<div id="memoWrap">' + g1 + g2 + g3 + g4 + g5 + g6 + g7 + g8 + "</div>"
        + '<div class="mf-empty" id="mfMemoEmpty" hidden>没有匹配的条目，换个关键词（函数名、定理名或符号）试试。</div>'
    )
    return '<section class="unit mth" id="formulas" data-unit="formulas" data-title="必背速查">\n' + head + "\n" + body + "\n</section>"
