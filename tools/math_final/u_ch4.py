# -*- coding: utf-8 -*-
"""第 4 章 不定积分。"""
from common import (mod, unit_head, sect_table, kpt, pit, eg, exset, qk_block,
                    fml, fm, fr, lm, bullets)


def build():
    head = unit_head("04", "不定积分", "第 4 章 · 3 节 · 期中未考",
                     "课件 3 节（4.1 / 4.2 / 4.3）　·　期中未考，期末新增　·　核心：基本积分表 / 凑微分 / 分部积分", "ch4")

    qk = qk_block(
        "ch4",
        [
            '基本积分表（反过来背导数表）：∫x<sup>μ</sup>dx = ' + fr("x<sup>μ+1</sup>", "μ+1") + ' + C（μ ≠ −1），∫' + fr("dx", "x") + ' = ln|x| + C，∫e<sup>x</sup>dx = e<sup>x</sup> + C，∫sin x dx = −cos x + C，∫cos x dx = sin x + C，∫sec²x dx = tan x + C，∫' + fr("dx", "1+x²") + ' = arctan x + C，∫' + fr("dx", "√(1−x²)") + ' = arcsin x + C',
            '第一类换元（凑微分）：∫f(φ(x))φ′(x)dx = ∫f(u)du；常用凑法：x dx = ' + fr("1", "2") + 'd(x²)，' + fr("dx", "x") + ' = d ln|x|，e<sup>x</sup>dx = de<sup>x</sup>，cos x dx = d sin x',
            '分部积分：∫u dv = uv − ∫v du；选 u 的顺序「反对幂三指」（反三角、对数、幂、三角、指数），前者为 u，后者为 dv',
        ],
        [
            '<b>不定积分的结果必须写 +C</b>；漏掉绝对值（∫dx/x = ln|x| + C）与漏掉系数 1/2 是最常见的两处失分。',
            '<b>第二类换元最后要回代：</b>t 换回 x（画直角三角形）；第一类换元不必回代但要标清 u 是谁。',
            '<b>分部积分 u 与 dv 选反</b>（如 ∫x arctan x dx 取 u = arctan x）；循环型两次分部后移项，最后补 +C。',
        ],
        [
            ("计算：直接积分 / 凑微分 / 分部（期末新增）", "约 12–16 分"),
            ("填空/选择：基本积分表、凑微分", "小题常客"),
            ("抽象型：已知原函数求 ∫x f′(x)dx", "证明/计算备用"),
        ],
        "4–5 小时",
        col3="期末怎么考",
    )

    lead = ('<p class="lead">第 4 章期中没有考，<b>期末一定会出现</b>，而且是第 5 章的前提——定积分最后都要靠原函数算出来。'
            '这一章不需要「聪明」，需要的是两样东西：基本积分表能默写，以及看到被积函数能立刻判断用哪条路。'
            '大纲只要求「掌握第一类换元和分部」、第二类换元「了解」，但三角代换、根式代换在例题和后续极限题里反复出现，建议一起掌握。</p>')

    m1 = mod("M1", "节与必会", "按教学大纲与课件节次 · 这一节必须会什么、期末怎么考", sect_table([
        ('<a href="#ch4-s1">第一节 不定积分的概念与性质</a><span class="pg">4.1</span>',
         "原函数与不定积分的关系、线性性质、基本积分表、直接积分法",
         "填空/选择：基本积分表；计算第一步：拆项、展开成表中形式"),
        ('<a href="#ch4-s2">第二节 换元积分法</a><span class="pg">4.2</span>',
         "第一类（凑微分，掌握）；第二类（三角代换、根式代换、倒代换，了解）",
         "计算主力：∫dx/[x(1+2ln x)] 型凑微分；√(a²−x²) 型三角代换"),
        ('<a href="#ch4-s3">第三节 分部积分法</a><span class="pg">4.3</span>',
         "∫u dv = uv − ∫v du；反对幂三指；循环型；抽象函数型",
         "计算常客：x ln x、x arctan x、e<sup>x</sup> sin x、已知原函数求积分"),
    ]))

    s1 = ('<div class="sect-h" id="ch4-s1">第一节 不定积分的概念与性质<span class="pgx">4.1 · 7 条</span></div>\n'
          + kpt("ch4-s1", [
              ("原函数与不定积分", "若 F′(x) = f(x)，称 F(x) 是 f(x) 的一个原函数；f 的全体原函数 F(x) + C 叫 f 的不定积分，记 ∫f(x)dx = F(x) + C。连续函数一定有原函数。"),
              ("求导与积分的互逆关系", "(∫f(x)dx)′ = f(x)；d∫f(x)dx = f(x)dx；∫F′(x)dx = F(x) + C；∫dF(x) = F(x) + C。求导与不定积分互为逆运算（相差一个常数）。"),
              ("线性性质", "∫[k<sub>1</sub>f(x) + k<sub>2</sub>g(x)]dx = k<sub>1</sub>∫f(x)dx + k<sub>2</sub>∫g(x)dx（k<sub>1</sub>、k<sub>2</sub> 为常数）。结果只写一个 +C。"),
              ("基本积分表（必背）", "∫k dx = kx + C；∫x<sup>μ</sup>dx = x<sup>μ+1</sup>/(μ+1) + C（μ ≠ −1）；∫dx/x = ln|x| + C；∫e<sup>x</sup>dx = e<sup>x</sup> + C；∫a<sup>x</sup>dx = a<sup>x</sup>/ln a + C；∫sin x dx = −cos x + C；∫cos x dx = sin x + C；∫sec²x dx = tan x + C；∫csc²x dx = −cot x + C；∫sec x tan x dx = sec x + C；∫csc x cot x dx = −csc x + C；∫dx/(1+x²) = arctan x + C；∫dx/√(1−x²) = arcsin x + C。"),
              ("扩展积分表（凑微分常用）", "∫tan x dx = −ln|cos x| + C；∫cot x dx = ln|sin x| + C；∫sec x dx = ln|sec x + tan x| + C；∫csc x dx = ln|csc x − cot x| + C；∫dx/(a²+x²) = (1/a)arctan(x/a) + C；∫dx/√(a²−x²) = arcsin(x/a) + C；∫dx/(x²−a²) = (1/2a)ln|(x−a)/(x+a)| + C；∫dx/√(x²±a²) = ln|x + √(x²±a²)| + C。"),
              ("直接积分三步", '① 恒等变形：拆项、展开、三角恒等式，把被积函数化成表中的项；② 逐项套表；③ 整理并写 +C。例：∫sin²x cos²x dx = ' + fr("1", "4") + '∫sin²2x dx = ' + fr("1", "8") + '∫(1 − cos 4x)dx = ' + fr("x", "8") + ' − ' + fr("sin 4x", "32") + ' + C。'),
              ("积不出初等函数的例子（了解）", "e<sup>−x²</sup>、sin x/x、1/ln x 的原函数存在（被积函数连续），但不是初等函数；题目不会要求把它们「积出来」，遇到要想到交换积分次序或变上限处理。"),
          ]))

    s2 = ('<div class="sect-h" id="ch4-s2">第二节 换元积分法<span class="pgx">4.2 · 7 条</span></div>\n'
          + kpt("ch4-s2", [
              ("第一类换元公式（凑微分）", "设 f(u) 有原函数，u = φ(x) 可导 ⇒ ∫f(φ(x))φ′(x)dx = ∫f(u)du = F(φ(x)) + C。方向：把 φ′(x)dx 凑成 du，不必回代。"),
              ("常用凑微分", 'dx = d(x + b)；x dx = ' + fr("1", "2") + 'd(x²)；x²dx = ' + fr("1", "3") + 'd(x³)；' + fr("dx", "x") + ' = d ln|x|；' + fr("dx", "x²") + ' = −d(' + fr("1", "x") + ')；' + fr("dx", "√x") + ' = 2d√x；e<sup>x</sup>dx = de<sup>x</sup>；cos x dx = d sin x；sin x dx = −d cos x；sec²x dx = d tan x；' + fr("dx", "1+x²") + ' = d arctan x；' + fr("dx", "√(1−x²)") + ' = d arcsin x。'),
              ("先恒等变形再凑", '∫tan x dx = −∫' + fr("d cos x", "cos x") + ' = −ln|cos x| + C；∫sec⁶x dx = ∫(tan²x + 1)²d(tan x)；∫sin²x cos⁵x dx = ∫sin²x(1 − sin²x)²d(sin x)；sin²x cos²x 用降幂或积化和差。'),
              ("第二类换元（了解）", "x = ψ(t) 单调可导且 ψ′(t) ≠ 0 ⇒ ∫f(x)dx = ∫f(ψ(t))ψ′(t)dt，算完把 t 用 ψ<sup>−1</sup>(x) 回代；三角代换时用直角三角形回代。"),
              ("三种三角代换", '√(a² − x²)：令 x = a sin t（t ∈ [−π/2, π/2]）；√(a² + x²)：令 x = a tan t（t ∈ (−π/2, π/2)）；√(x² − a²)：令 x = a sec t。例：∫√(a² − x²)dx = ' + fr("a²", "2") + 'arcsin' + fr("x", "a") + ' + ' + fr("x", "2") + '√(a² − x²) + C。'),
              ("根式代换、倒代换与配方", '带 √(ax + b) 令 t = √(ax + b)（如 ∫(x + 2)/√(2x + 1)dx 令 t = √(2x + 1)）；分母次数高用倒代换 x = 1/t；二次三项式先配方：∫dx/(x² + 2x + 3) = ∫d(x + 1)/[(x + 1)² + 2] = ' + fr("1", "√2") + 'arctan' + fr("x + 1", "√2") + ' + C。'),
              ("例：根式代换", '求 ∫' + fr("x + 2", "√(2x + 1)") + 'dx：令 t = √(2x + 1)，则 x = (t² − 1)/2，dx = t dt，被积函数化为 (t² + 3)/2。积分得 t³/6 + 3t/2 + C，再用 t = √(2x + 1) 回代。'),
          ]))

    s3 = ('<div class="sect-h" id="ch4-s3">第三节 分部积分法<span class="pgx">4.3 · 7 条</span></div>\n'
          + kpt("ch4-s3", [
              ("分部积分公式", "∫u dv = uv − ∫v du，即 ∫u(x)v′(x)dx = u(x)v(x) − ∫u′(x)v(x)dx。由乘积求导公式 (uv)′ = u′v + uv′ 两边积分移项得到。"),
              ("选取 u 与 dv 的原则", "① v 容易求出；② ∫v du 比 ∫u dv 容易算。口诀「<b>反对幂三指</b>」：反三角、对数、幂函数、三角函数、指数函数，排在前的作 u，排在后的作 dv。"),
              ("三类常见题型", "<b>幂 × 三角/指数</b>：u = 幂函数（∫x cos x dx、∫x²sin x dx、∫x e<sup>x</sup>dx）；<b>幂 × 对数/反三角</b>：u = 对数或反三角（∫x ln x dx、∫x arctan x dx）；<b>只有对数/反三角</b>：u = 它，dv = dx（∫ln x dx = x ln x − x + C，∫arctan x dx = x arctan x − ½ln(1 + x²) + C）。"),
              ("循环型", "∫e<sup>x</sup> sin x dx、∫e<sup>x</sup> cos x dx、∫sec³x dx：连续两次分部后右边再次出现原积分，移项解出，最后补 +C。两次分部设 u 的「类型」必须一致（都设三角，或都设指数）。"),
              ("抽象函数型", '已知 f(x) 的一个原函数是 F(x)，则 ∫x f′(x)dx = ∫x df(x) = x f(x) − ∫f(x)dx = x f(x) − F(x) + C。例 10：F(x) = (cos x)/x ⇒ ∫x f′(x)dx = −sin x − ' + fr("2cos x", "x") + ' + C。'),
              ("表格法（快速计算 / 检查）", "对 ∫P(x)e<sup>ax</sup>dx 型：一列写 P(x) 逐次求导直到 0，另一列写 e<sup>ax</sup> 逐次积分，符号 + − + − … 交错相乘相加。草稿纸和选择题很好用，大题仍建议写分部步骤。"),
              ("三个必练结果", '∫x ln x dx = ' + fr("1", "2") + 'x²ln x − ' + fr("1", "4") + 'x² + C；∫x arctan x dx = ' + fr("1", "2") + '(x² + 1)arctan x − ' + fr("x", "2") + ' + C；∫' + fr("ln cos x", "cos²x") + 'dx = tan x·ln cos x + tan x − x + C。'),
          ]))

    m2 = mod("M2", "逐节知识点", "按课件节次 · 定义 / 条件 / 公式 / 套路", s1 + s2 + s3)

    egs = (
        eg(1, '求 ∫' + fr("dx", "x²(1 + x²)") + '。<span class="qz-tag">4.1 例 7 同型</span>',
           '拆项：' + fr("1", "x²(1 + x²)") + ' = ' + fr("(1 + x²) − x²", "x²(1 + x²)") + ' = ' + fr("1", "x²") + ' − ' + fr("1", "1 + x²") + '。<br>原式 = ∫(x<sup>−2</sup> − ' + fr("1", "1 + x²") + ')dx = <b>−' + fr("1", "x") + ' − arctan x + C</b>。',
           '分母是两个因子的乘积、分子是它们的差/和时，优先拆项；拆完逐项套表。', "直接积分"),
        eg(2, '求 ∫' + fr("dx", "sin²x cos²x") + '。<span class="qz-tag">4.1 例 10 同型</span>',
           '用 sin²x + cos²x = 1 拆分子：' + fr("1", "sin²x cos²x") + ' = ' + fr("sin²x + cos²x", "sin²x cos²x") + ' = ' + fr("1", "cos²x") + ' + ' + fr("1", "sin²x") + ' = sec²x + csc²x。<br>原式 = tan x − cot x + C。',
           '三角有理式先看能不能用 sin² + cos² = 1 拆；∫sec²x = tan x，∫csc²x = −cot x（负号别丢）。', "三角恒等"),
        eg(3, '求 ∫sin²x cos²x dx。<span class="qz-tag">4.2 例 13 同型</span>',
           '先降幂：sin x cos x = ' + fr("1", "2") + 'sin 2x ⇒ sin²x cos²x = ' + fr("1", "4") + 'sin²2x = ' + fr("1", "8") + '(1 − cos 4x)。<br>原式 = ' + fr("1", "8") + '∫(1 − cos 4x)dx = <b>' + fr("x", "8") + ' − ' + fr("sin 4x", "32") + ' + C</b>。',
           '偶次幂的 sin/cos 乘积用倍角降幂；∫cos 4x dx = ¼sin 4x，系数别漏。', "降幂"),
        eg(4, '求 ∫' + fr("dx", "x(1 + 2ln x)") + '。<span class="qz-tag">4.2 例 6</span>',
           '注意到 ' + fr("dx", "x") + ' = d ln x，而 d(1 + 2ln x) = 2' + fr("dx", "x") + '，所以 ' + fr("dx", "x") + ' = ' + fr("1", "2") + 'd(1 + 2ln x)。<br>原式 = ' + fr("1", "2") + '∫' + fr("d(1 + 2ln x)", "1 + 2ln x") + ' = <b>' + fr("1", "2") + 'ln|1 + 2ln x| + C</b>。',
           '凑微分的核心是「多退少补」：先写成 d(1 + 2ln x)，再把多出来的系数 2 补成 1/2。', "凑微分"),
        eg(5, '求 ∫sec⁶x dx。<span class="qz-tag">4.2 例 8 同型</span>',
           'sec⁶x = (sec²x)²·sec²x = (tan²x + 1)²·sec²x，且 sec²x dx = d(tan x)。<br>原式 = ∫(tan⁴x + 2tan²x + 1)d(tan x) = <b>' + fr("1", "5") + 'tan⁵x + ' + fr("2", "3") + 'tan³x + tan x + C</b>。',
           '正割偶次幂：留一个 sec²x 凑 d(tan x)，其余用 sec² = 1 + tan² 换成 tan。', "凑微分"),
        eg(6, '求 ∫' + fr("dx", "x² + 2x + 3") + '。<span class="qz-tag">4.2 例 20 同型</span>',
           '配方：x² + 2x + 3 = (x + 1)² + 2，且 d(x + 1) = dx。<br>原式 = ∫' + fr("d(x + 1)", "(x + 1)² + (√2)²") + ' = <b>' + fr("1", "√2") + 'arctan' + fr("x + 1", "√2") + ' + C</b>。',
           '二次三项式分母一律先配方，再用 ∫du/(u² + a²) = (1/a)arctan(u/a) + C。', "配方"),
        eg(7, '求 ∫x ln x dx。<span class="qz-tag">4.3 例 2</span>',
           '按「反对幂三指」：ln x 是对数，排幂函数前，取 u = ln x，dv = x dx = d(' + fr("1", "2") + 'x²)。<br>原式 = ' + fr("1", "2") + 'x²ln x − ' + fr("1", "2") + '∫x²·' + fr("1", "x") + 'dx = <b>' + fr("1", "2") + 'x²ln x − ' + fr("1", "4") + 'x² + C</b>。',
           '对数函数作 u（求导后变 1/x 变简单），幂函数凑进 dv；负号与 1/2 系数别丢。', "分部"),
        eg(8, '求 ∫x arctan x dx。<span class="qz-tag">4.3 例 3</span>',
           'u = arctan x，dv = x dx = d(x²/2)。<br>原式 = ' + fr("1", "2") + 'x²arctan x − ' + fr("1", "2") + '∫' + fr("x²", "1 + x²") + 'dx<br>= ' + fr("1", "2") + 'x²arctan x − ' + fr("1", "2") + '∫(1 − ' + fr("1", "1 + x²") + ')dx<br>= ' + fr("1", "2") + 'x²arctan x − ' + fr("x", "2") + ' + ' + fr("1", "2") + 'arctan x + C = <b>' + fr("1", "2") + '(x² + 1)arctan x − ' + fr("x", "2") + ' + C</b>。',
           '反三角作 u；剩下的 ∫x²/(1 + x²)dx 用「加 1 减 1」拆成 1 − 1/(1 + x²)。', "分部"),
        eg(9, '求 ∫e<sup>x</sup> sin x dx。<span class="qz-tag">4.3 例 4</span>',
           '第一次：u = sin x，dv = e<sup>x</sup>dx ⇒ ∫e<sup>x</sup>sin x dx = e<sup>x</sup>sin x − ∫e<sup>x</sup>cos x dx。<br>第二次对 ∫e<sup>x</sup>cos x dx 仍设 u = cos x：= e<sup>x</sup>cos x + ∫e<sup>x</sup>sin x dx。<br>代回：I = e<sup>x</sup>sin x − e<sup>x</sup>cos x − I ⇒ 2I = e<sup>x</sup>(sin x − cos x) ⇒ I = <b>' + fr("e<sup>x</sup>", "2") + '(sin x − cos x) + C</b>。',
           '循环型：两次分部的 u 都取三角函数（或都取指数），得到 I = … − I 再移项；移项后除 2，最后别忘了 +C。', "循环分部"),
        eg(10, '已知 f(x) 的一个原函数是 ' + fr("cos x", "x") + '，求 ∫x f′(x)dx。<span class="qz-tag">4.3 例 8</span>',
           '不要先求 f′！分部：∫x f′(x)dx = ∫x df(x) = x f(x) − ∫f(x)dx。<br>由题意 ∫f(x)dx = ' + fr("cos x", "x") + ' + C<sub>0</sub>，且 f(x) = (' + fr("cos x", "x") + ')′。<br>所以原式 = x·(' + fr("cos x", "x") + ')′ − ' + fr("cos x", "x") + ' + C = −sin x − ' + fr("cos x", "x") + ' − ' + fr("cos x", "x") + ' + C = <b>−sin x − ' + fr("2cos x", "x") + ' + C</b>。',
           '看到「f(x) 的一个原函数是 …」：∫f(x)dx 就是那个函数 +C，f(x) 是它的导数；用分部把 f′ 转成 f。', "抽象函数"),
    )

    m3 = mod("M3", "典型例题", "先点「遮住解答」自己做，再展开对照", egs)

    m4 = mod("M4", "易错点与对点自测", "扣分常从这里开始；自测先做再展开",
             '<div class="sect-h">易错清单<span class="pgx">按积分常见失分点整理</span></div>'
             + pit([
                 "<b>忘写 +C。</b>不定积分的结果是函数族；同一个题里出现多个积分，合并成最后一个 +C。",
                 "<b>∫dx/x = ln|x| + C，∫tan x dx = −ln|cos x| + C：</b>绝对值不能丢（x 可能为负）。",
                 "<b>凑微分的系数与符号：</b>x dx = ½d(x²)，dx/x² = −d(1/x)，e<sup>−x</sup>dx = −de<sup>−x</sup>；「多退少补」别只退不补。",
                 "<b>第二类换元：</b>三角代换要设限保证单调，最后必须回代 x（画直角三角形）；根式代换 t = √(ax + b) 要同时换 dx。",
                 "<b>分部积分按「反对幂三指」选 u；</b>循环型两次分部 u 的类型一致，移项后记得 +C。",
                 "<b>复杂分式先恒等变形</b>（拆项、配方、三角恒等式），硬凑微分容易绕远。",
                 "<b>原函数存在 ≠ 原函数是初等函数：</b>连续函数一定有原函数；e<sup>−x²</sup>、sin x/x 积不出初等函数。",
             ])
             + '<div class="sect-h">对点自测<span class="pgx">5 题 · 先动笔再展开</span></div>'
             + exset([
                 ('求 ∫' + fr("(x − 2)²", "x") + 'dx。',
                  '展开拆分：' + fr("(x − 2)²", "x") + ' = x − 4 + ' + fr("4", "x") + '。<br>原式 = ' + fr("x²", "2") + ' − 4x + 4ln|x| + C。',
                  '假分式先做多项式除法或展开拆项，再逐项积分。'),
                 ('求 ∫' + fr("dx", "x(x² + 1)") + '。',
                  '拆项：' + fr("1", "x(x² + 1)") + ' = ' + fr("1", "x") + ' − ' + fr("x", "x² + 1") + '。<br>原式 = ln|x| − ' + fr("1", "2") + 'ln(x² + 1) + C（第二项凑 ½d(x² + 1)）。',
                  'x² + 1 恒正，ln 不必加绝对值；系数 1/2 来自 x dx = ½d(x²)。'),
                 ('求 ∫x e<sup>x</sup>dx。',
                  'u = x，dv = e<sup>x</sup>dx = de<sup>x</sup>：原式 = x e<sup>x</sup> − ∫e<sup>x</sup>dx = (x − 1)e<sup>x</sup> + C。',
                  '「幂 × 指数」取幂函数为 u，一次分部就结束。'),
                 ('求 ∫ln x dx。',
                  'u = ln x，dv = dx：原式 = x ln x − ∫x·' + fr("1", "x") + 'dx = x ln x − x + C。',
                  '只有对数（或反三角）时，dv = dx 是标准做法。'),
                 ('求 ∫√(a² − x²)dx（a &gt; 0）。',
                  '令 x = a sin t，t ∈ [−π/2, π/2]，dx = a cos t dt，√(a² − x²) = a cos t。<br>原式 = a²∫cos²t dt = ' + fr("a²", "2") + '∫(1 + cos 2t)dt = ' + fr("a²", "2") + '(t + ' + fr("1", "2") + 'sin 2t) + C = ' + fr("a²", "2") + 't + ' + fr("a²", "2") + 'sin t cos t + C。<br>回代 sin t = x/a，cos t = √(a² − x²)/a，t = arcsin(x/a)：<br>原式 = ' + fr("a²", "2") + 'arcsin' + fr("x", "a") + ' + ' + fr("x", "2") + '√(a² − x²) + C。',
                  '第二类换元的标准流程：设 t → 化简 → 积分 → 画三角形回代；sin 2t = 2 sin t cos t 再回代更方便。'),
             ]))

    inner = lead + m1 + m2 + m3 + m4
    return '<section class="unit mth" id="ch4" data-unit="ch4" data-title="不定积分">\n' + head + "\n" + qk + "\n" + inner + "\n</section>"
