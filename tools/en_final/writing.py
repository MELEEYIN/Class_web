# -*- coding: utf-8 -*-
"""写作 · 议论文（15 分）单元。"""
from common import mod, unit_head, qk_block, essay, bullets


def build():
    head = unit_head("01", "写作 · 议论文", "15 分 · 120–180 词 · 建议 25–30 分钟",
                     "文体：议论文（论点 + 论据 + 论证）　·　字数：120–180 词，目标 155–170 词　·　结构：开头亮立场，主体两理由 + 让步，结尾收束", "writing")

    qk = qk_block(
        "writing",
        [
            '<b>三段骨架：</b>开头 = 背景 + 争议 + <b>立场句（thesis）</b>；主体 = 理由 1 + 解释 + 例证，理由 2 + 解释（+ 让步反驳）；结尾 = 重申立场 + 建议/呼吁。',
            '<b>字数预算（155–170 词）：</b>开头 35–45 词，主体 85–100 词，结尾 25–35 词。每段 3–5 句，<b>不写只有一句话的段落</b>。',
            '<b>立场句与让步句：</b>In my view, … / I would argue that …；Admittedly, … However, … —— 先承认对方一点，再转回自己，逻辑立刻显得成熟。',
        ],
        [
            '<b>立场摇摆：</b>开头说「两者都重要」，结尾又倒向一边；议论文只能有一个清楚的主立场（可以承认对方合理，但立场不变）。',
            '<b>只有观点没有论证：</b>“I think it is good because it is good.” 每个理由后面必须跟 1–2 句解释或一个具体例子。',
            '<b>模板痕迹过重 / 跑题：</b>“Every coin has two sides” 这类空开头尽量不用；开头第一句就要扣住题目关键词。',
            '<b>基础错误比生词更致命：</b>主谓一致、单复数、时态、冠词、拼写 —— 留 3 分钟专门检查。',
        ],
        [
            ("篇章结构 + 句型库", "先背骨架"),
            ("4 篇范文（可遮住背诵）", "每篇 150–175 词"),
            ("6 道预测题提纲", "考场直接套"),
            ("写作练习区", "实时数字数"),
        ],
        "2–3 天",
    )

    lead = ('<p class="lead">写作只考一种文体：<b>议论文（argumentative essay）</b>，120–180 词，15 分。'
            '它不考文采，考的是三件事：<b>有没有清楚的立场、理由能不能站住、英语句子是否像样</b>。'
            '这一章按「结构 → 句型 → 范文 → 预测题 → 自检」来排：先把骨架背熟，再用 4 篇范文把骨架填成文章，'
            '最后用 6 道预测题在考场上换题不换骨架。</p>')

    # ------------------------------------------------------------ M1 结构
    m1 = mod("M1", "阅卷看什么 · 议论文骨架", "内容、结构、语言三块；先搭骨架再填句子", (
        '<div class="en-grid3">'
        '<div class="mf-card"><h5>① 内容（切题 + 论证）</h5><ul>'
        '<li>第一句就出现题目关键词，不绕弯。</li>'
        '<li>立场明确：支持 / 反对 / 有限支持，三选一。</li>'
        '<li>两个理由，每个理由都有解释或例子。</li>'
        '<li>不说空话：把 reason 落到 <b>students / young people / our daily life</b> 等具体对象。</li>'
        '</ul></div>'
        '<div class="mf-card"><h5>② 结构（让阅卷人一眼看懂）</h5><ul>'
        '<li>三段或四段：开头 / 主体 / 结尾；段落之间空一行（或首行缩进）。</li>'
        '<li>每段第一句是主题句，后面全是支撑。</li>'
        '<li>用连接词标出逻辑：To begin with / What is more / Admittedly / However / In conclusion。</li>'
        '<li>字数 120–180：少于 120 直接扣，超过 180 不加分还可能多错。</li>'
        '</ul></div>'
        '<div class="mf-card"><h5>③ 语言（准确优先于花哨）</h5><ul>'
        '<li>先保证句子正确：主谓一致、时态、单复数、冠词。</li>'
        '<li>用 3–5 个高级结构点缀：定语从句、非谓语、强调句、There be、not only…but also。</li>'
        '<li>避免口语：a lot of → many / considerable；kids → children；stuff → things。</li>'
        '<li>同一表达不重复三遍：important / good / think 各准备 2–3 个替换。</li>'
        '</ul></div>'
        '</div>'
        '<div class="sect-h" id="writing-s1">三段式：每段写什么、写几句、写多少词<span class="pgx">考场直接照着填</span></div>'
        '<div class="mf-steps">'
        '<div class="mf-step"><div class="st-h"><b>开头段</b><em>3 句 · 35–45 词</em></div>'
        '<p><span class="en-mini">Introduction</span>背景 → 争议 → 立场，一句一层。</p>'
        '<ol><li><b>背景句：</b>Nowadays, an increasing number of college students …</li>'
        '<li><b>争议句：</b>Some people believe that …, while others hold the opposite view.</li>'
        '<li><b>立场句（必写）：</b>In my view, … / I would argue that …</li></ol></div>'
        '<div class="mf-step"><div class="st-h"><b>主体段</b><em>5–7 句 · 85–100 词</em></div>'
        '<p><span class="en-mini">Body</span>两个理由，每个理由 = 主题句 + 解释 + 例证。</p>'
        '<ol><li><b>理由 1：</b>To begin with, … ／ For one thing, …</li>'
        '<li>解释：This is because … ／ In other words, …</li>'
        '<li>例证：For example, … ／ Take … as an example.</li>'
        '<li><b>理由 2：</b>What is more, … ／ For another, …</li>'
        '<li><b>让步反驳（加分项）：</b>Admittedly, … However, …</li></ol></div>'
        '<div class="mf-step"><div class="st-h"><b>结尾段</b><em>2–3 句 · 25–35 词</em></div>'
        '<p><span class="en-mini">Conclusion</span>重申立场 → 建议 / 呼吁 / 展望。</p>'
        '<ol><li><b>总结：</b>In conclusion, … / All things considered, …</li>'
        '<li><b>建议：</b>Therefore, we should … ／ It is high time that we …</li>'
        '<li><b>强调（可选）：</b>Only in this way can we …</li></ol></div>'
        '</div>'
        '<div class="mf-note ok"><b>字数怎么卡：</b>目标 155–170 词。写到 150 词左右就准备收尾；'
        '主体段如果只写了一个理由，再加一句 <b>Another reason is that …</b>；如果超过 180，先删重复的形容词和 "I think"。'
        '考前用几篇范文数一数：每行大约 8–10 词，150 词大约是 16–18 行手写。</div>'
    ))

    # ------------------------------------------------------------ M2 句型库
    sent_open = [
        ("背景 / 现象", "Nowadays, an increasing number of college students choose to …"),
        ("背景 / 现象", "With the rapid development of technology, it has become common for … to …"),
        ("背景 / 现象", "In recent years, … has attracted wide attention across the country."),
        ("争议", "Some people believe that …, while others hold the opposite view."),
        ("争议", "Opinions vary greatly when it comes to whether …"),
        ("亮明观点", "In my view, … deserves our active attention."),
        ("亮明观点", "I would argue that … is more valuable than …"),
        ("亮明观点", "From my perspective, the advantages of … far outweigh its disadvantages."),
        ("亮明观点（有限支持）", "… is beneficial, provided that it does not come at the expense of …"),
    ]
    sent_body = [
        ("理由 1", "To begin with, … offers experience that textbooks cannot provide."),
        ("理由 2", "What is more, … / In addition, … / Another reason lies in …"),
        ("并列理由", "For one thing, … For another, …"),
        ("解释", "This is because … ／ In other words, … ／ What this means is that …"),
        ("举例", "For example, … ／ For instance, … ／ Take … as an example."),
        ("举例（转述）", "A student who … learns how to …"),
        ("因果", "As a result, … ／ Therefore, … ／ Consequently, …"),
        ("让步", "Admittedly, … ／ It is true that …, but … ／ Some may argue that …"),
        ("反驳", "However, this problem can be avoided if …"),
        ("反驳", "Yet a list of 500 contacts cannot replace one person who truly knows us."),
        ("对比", "…, while … ／ … rather than … ／ Unlike …, …"),
        ("递进", "Not only does it …, but it also …"),
        ("强调", "The key lies in how we use it — as a supplement rather than a substitute."),
        ("数据/常识", "It is common knowledge that … ／ No one can deny that …"),
    ]
    sent_end = [
        ("总结", "In conclusion, … matters more than …"),
        ("总结", "All things considered, … is worth …"),
        ("总结", "In short, … are beneficial as long as …"),
        ("建议", "Therefore, families and schools should introduce … to the young."),
        ("建议", "It is high time that we took action to …"),
        ("呼吁", "We should invest our time and sincerity in …"),
        ("展望", "Only in this way can we … ／ With joint efforts, … will …"),
    ]
    sent_link = [
        ("递进", "in addition / moreover / what is more / furthermore / besides"),
        ("转折", "however / nevertheless / on the other hand / in contrast / yet"),
        ("让步", "admittedly / it is true that … / although / though / even though"),
        ("因果", "as a result / therefore / consequently / thus / for this reason"),
        ("举例", "for example / for instance / take … as an example / a case in point is"),
        ("并列", "to begin with … / for one thing … for another … / first … second …"),
        ("总结", "in conclusion / in short / all things considered / to sum up"),
        ("强调", "in fact / indeed / especially / above all / more importantly"),
    ]
    sent_upgrade = [
        ("very important", "vital / crucial / essential / significant"),
        ("very good", "excellent / beneficial / valuable / rewarding"),
        ("very bad", "harmful / detrimental / damaging"),
        ("I think", "In my view / From my perspective / I would argue that"),
        ("more and more", "an increasing number of + 复数 / increasingly + adj."),
        ("a lot of", "a wide range of / considerable / numerous"),
        ("get", "obtain / gain / acquire"),
        ("help", "facilitate / contribute to / be beneficial to"),
        ("show", "demonstrate / indicate / reveal"),
        ("solve", "address / tackle / deal with"),
        ("because of", "owing to / due to / on account of"),
        ("so", "therefore / consequently / as a result"),
        ("people", "individuals / the public / young people"),
        ("use", "make use of / take advantage of / utilize"),
        ("can't live without", "be indispensable to"),
        ("make … better", "improve / enhance / promote"),
        ("Finally", "Ultimately / In the end / Last but not least"),
        ("I agree with", "I am in favor of / I support the view that"),
        ("think about", "consider / take … into consideration"),
        ("big", "considerable / substantial / enormous"),
    ]

    def s_tbl(rows):
        trs = "".join('<tr><td class="fn">%s</td><td class="sen">%s</td></tr>' % r for r in rows)
        return '<table class="en-tbl sent"><colgroup><col style="width:22%%"><col style="width:78%%"></colgroup><thead><tr><th>功能</th><th>句型</th></tr></thead><tbody>%s</tbody></table>' % trs

    def u_tbl(rows):
        trs = "".join('<tr><td class="fn">%s</td><td class="sen">%s</td></tr>' % r for r in rows)
        return '<table class="en-tbl up"><colgroup><col style="width:34%%"><col style="width:66%%"></colgroup><thead><tr><th>普通写法</th><th>升级表达</th></tr></thead><tbody>%s</tbody></table>' % trs

    m2 = mod("M2", "句型库 · 衔接词 · 升级替换", "每类背 2–3 句就够，考场上能想起来才算会", (
        '<div class="sect-h" id="writing-s2">开头段句型<span class="pgx">背景 → 争议 → 立场</span></div>'
        + s_tbl(sent_open)
        + '<div class="sect-h" id="writing-s3">主体段句型<span class="pgx">理由 → 解释 → 例证 → 让步 → 反驳</span></div>'
        + s_tbl(sent_body)
        + '<div class="sect-h" id="writing-s4">结尾段句型<span class="pgx">总结 → 建议 → 呼吁</span></div>'
        + s_tbl(sent_end)
        + '<h4 class="mf-sub">衔接词速查（每类记 2 个，不要通篇 however / so）</h4>'
        + s_tbl(sent_link)
        + '<h4 class="mf-sub">升级替换：把小学生词汇换成四六级表达</h4>'
        + u_tbl(sent_upgrade)
        + '<div class="mf-note"><b>用法：</b>看到题目先写立场句（从上面挑 1 句），再选 2 个理由，'
          '每个理由配 1 个句型 + 1 个例子。全文用 3–5 个高级结构即可，全部用长句反而容易出错。</div>'
    ))

    # ------------------------------------------------------------ M3 范文
    e1 = essay(
        1,
        '<b>Should College Students Take Part-Time Jobs?</b><span class="qz-tag">Unit 1 · College Life</span>',
        '<span class="en-guide"><b>审题：</b>正方 = 值得做（能力、独立、钱）；反方 = 耽误学习；推荐立场：<b>有限支持</b>（provided that 不牺牲学业）。</span>',
        [
            ("开头", "Many college students wonder whether they should take a part-time job while studying. In my view, a part-time job is worth trying, provided that it does not come at the expense of academic work."),
            ("主体", "To begin with, a part-time job offers experience that textbooks cannot provide. Working as a tutor or a shop assistant, students learn to communicate with different people and to manage their time wisely. These skills will serve them well in their future careers. In addition, earning their own money helps students understand the value of hard work and become more independent of their parents."),
            ("让步", "Admittedly, working too many hours may leave students exhausted and affect their grades. However, this problem can be avoided if students set clear limits. Working ten hours a week, for instance, is usually manageable."),
            ("结尾", "In short, part-time jobs are beneficial as long as students keep their priorities in order. With careful planning, they can gain valuable experience without sacrificing their studies."),
        ],
        '<b>亮点：</b>① <i>provided that …</i> 限定立场，逻辑更严谨；② <i>Working as a tutor or a shop assistant, students learn …</i> 现在分词作状语；'
        '③ <i>serve them well in their future careers</i>（来自 Unit 1 课文表达）；④ <i>Admittedly … However …</i> 让步反驳；'
        '⑤ <i>as long as …</i> 收尾重申条件。<br><b>可迁移：</b>任何「有限支持」型题目都能用「worth doing, provided that … / beneficial as long as …」的立场句。',
        "159 词 · 有限支持"
    )
    e2 = essay(
        2,
        '<b>Will AI Replace Language Learning?</b><span class="qz-tag">Unit 5 · Language Learning</span>',
        '<span class="en-guide"><b>审题：</b>有人觉得翻译软件万能 → 学外语没用；推荐立场：<b>反对</b>，AI 是助手（supplement）不是替代（substitute）。</span>',
        [
            ("开头", "Some people argue that with translation apps becoming increasingly powerful, learning a foreign language is a waste of time. I disagree. Although technology has made communication easier, it cannot replace the experience of learning a language."),
            ("主体", "For one thing, language is more than a tool for exchanging information; it carries culture and ways of thinking. When we learn a language, we learn how other people express humor, respect and emotion, which a machine can hardly convey. For another, real conversations require instant responses. Talking with a classmate or a native speaker builds confidence and fluency that no app can fully offer. Translation software may help us understand a menu, but it cannot make friends for us."),
            ("让步", "Of course, AI can be a useful assistant. It can correct our pronunciation and provide materials at any time. The key lies in how we use it — as a supplement rather than a substitute."),
            ("结尾", "In conclusion, AI will not replace language learning; it will reward those who combine technology with real practice."),
        ],
        '<b>亮点：</b>① <i>Although …, it cannot …</i> 先让步再亮观点；② <i>more than a tool for exchanging information; it carries …</i> 分号并列；'
        '③ <i>which a machine can hardly convey</i> 非限制性定语从句；④ <i>may help … but it cannot make friends for us</i> 对比收尾；'
        '⑤ <i>as a supplement rather than a substitute</i> 对称表达（rather than 比 not 更书面）。',
        "169 词 · 反对"
    )
    e3 = essay(
        3,
        '<b>Should We Protect Traditional Food Culture?</b><span class="qz-tag">Unit 6 · Food and Culture</span>',
        '<span class="en-guide"><b>审题：</b>背景 = 快餐流行、传统菜消失；推荐立场：<b>支持保护</b>；理由 = 文化记忆、营养均衡；措施 = 家庭与学校。</span>',
        [
            ("开头", "Fast food has spread rapidly among young people, while many traditional dishes are disappearing from family tables. I believe that traditional food culture deserves our active protection."),
            ("主体", "First of all, traditional food carries history and memory. A dish like dumplings or zongzi is more than a recipe; it tells stories about festivals, families and places. Without these foods, we would lose part of our cultural identity. Moreover, traditional dishes are often more balanced and nutritious than fast food, which is high in oil and sugar. Eating traditional meals helps us stay healthy and preserves the wisdom of our ancestors."),
            ("让步", "Some may argue that fast food is a symbol of modern life and traditional food will survive on its own. However, young people are losing both the recipes and the stories behind them. If no one cooks the old dishes, they will exist only in photographs."),
            ("结尾", "Therefore, families and schools should introduce traditional food to the young through cooking classes and festivals. Only when we cook, taste and talk about it can a food culture stay alive."),
        ],
        '<b>亮点：</b>① <i>while many traditional dishes are disappearing</i> 对比背景；② <i>more than a recipe; it tells stories …</i> 定义 + 分号；'
        '③ <i>Without these foods, we would lose …</i> 虚拟语气；④ <i>Some may argue that … However, …</i> 树靶反驳；'
        '⑤ <i>Only when … can a food culture stay alive</i> 部分倒装收尾（Only + 状语放句首，主句倒装）。',
        "176 词 · 支持"
    )
    e4 = essay(
        4,
        '<b>Quality or Quantity: What Matters More in Friendship?</b><span class="qz-tag">Unit 2 · Relationships</span>',
        '<span class="en-guide"><b>审题：</b>比较型议论文 —— 不要只写「朋友重要」，必须回应「少而深 vs 多而浅」；推荐立场：<b>质量更重要</b>（但承认泛交也有用）。</span>',
        [
            ("开头", "Some students try to make as many friends as possible in college, believing that a wide social circle brings more opportunities. However, I would argue that a few close friends are more valuable than a large number of acquaintances."),
            ("主体", "To begin with, close friends offer genuine support that acquaintances cannot. When I struggled with my first exam, it was my roommate who stayed up late explaining the notes to me. Real friendship requires time and trust; it is built through shared experiences rather than a brief conversation. What is more, close friends are honest with us. They point out our mistakes and help us grow, while acquaintances say only what we want to hear."),
            ("让步", "Of course, making acquaintances is not useless; they broaden our horizons and may become friends. Yet a list of five hundred contacts cannot replace one person who truly knows us."),
            ("结尾", "In conclusion, the quality of relationships matters more than the quantity. We should invest our time and sincerity in a few trusted friends rather than collect names."),
        ],
        '<b>亮点：</b>① 开头用 <i>Some students … However, I would argue that …</i> 回应比较型题目；② <i>it was my roommate who stayed up late …</i> 强调句 + 具体例子；'
        '③ <i>requires time and trust; it is built through … rather than …</i> 分号 + 对比；④ <i>Yet a list of five hundred contacts cannot replace one person who truly knows us</i> 反驳句；'
        '⑤ 结尾 <i>invest our time and sincerity in … rather than collect names</i> 首尾呼应。',
        "171 词 · 比较型"
    )

    m3 = mod("M3", "范文四篇", "先自己列提纲（开头立场 + 两个理由 + 让步），再点「遮住解答」对照", e1 + e2 + e3 + e4)

    # ------------------------------------------------------------ M4 预测题
    outlines = [
        ("Should College Education Focus on Job Skills or Personal Growth?", "大学教育该重职业技能还是个人成长？",
         "立场：两者不矛盾，但<b>个人成长更根本</b>（会学比学会更重要）。",
         ["理由 1：技能会过时，学习能力与思维方式让人持续适应（adapt to change）。",
          "理由 2：大学同时培养独立、沟通与责任感，这些决定职业能走多远。",
          "让步：职业技能确实帮助学生就业（employable），可开设实习/实践课兼顾。"],
         "job skills · personal growth · adapt to change · independent · critical thinking · in the long run"),
        ("Does Social Media Bring People Closer?", "社交媒体让人更近还是更远？",
         "立场：<b>取决于怎么用</b>，但不能替代面对面的关系。",
         ["理由 1：它让远方的人保持联系（keep in touch），分享生活更方便。",
          "理由 2：过度刷屏挤占了真实相处时间，点赞≠关心。",
          "让步：线上交流降低了联系成本；关键在自我控制。"],
         "keep in touch · face-to-face · real relationship · take up time · be addicted to · quality time"),
        ("Are Hobbies a Waste of Time?", "培养爱好是浪费时间吗？",
         "立场：<b>不是</b>；有节制的爱好反而让人更高效。",
         ["理由 1：爱好让人放松（unwind）、恢复精力，反过来提高学习效率。",
          "理由 2：长期坚持一项爱好能带来成就感、耐力和新朋友。",
          "让步：沉迷（be addicted to）确实耽误正事；要设定时间边界。"],
         "unwind · refresh · take up · be addicted to · make the most of · strike a balance"),
        ("Is Self-Study More Effective than Classroom Learning?", "自学比课堂学习更有效吗？",
         "立场：<b>两者互补</b>；自学更灵活，课堂提供反馈与节奏。",
         ["理由 1：自学可以按自己的节奏（at one's own pace）反复看，针对薄弱点。",
          "理由 2：课堂有老师纠正、同学互动，口语与思维在交流中进步。",
          "让步：自学容易走弯路、难以坚持；需要计划与检测。"],
         "at one's own pace · pick up · make progress · rely on · be afraid of · strategy"),
        ("Should Schools Offer Cooking Classes?", "学校应该开设烹饪课吗？",
         "立场：<b>支持</b>；是生活技能，也是文化传承。",
         ["理由 1：自己做饭更健康、省钱，是一辈子用得上的生活技能。",
          "理由 2：烹饪课让年轻人了解传统饮食，把老菜谱传下去。",
          "让步：课时有限、有人觉得浪费学习时间；可作为选修或社团。"],
         "cuisine · recipe · nutritious · cut down on · traditional culture · pass down"),
        ("Is Failure a Better Teacher than Success?", "失败比成功更能教会人吗？",
         "立场：<b>失败教得更多</b>，但前提是愿意反思。",
         ["理由 1：失败暴露问题，逼我们找原因、改方法。",
          "理由 2：经历挫折的人更能理解他人、抗压能力更强。",
          "让步：成功带来信心；只成功不反思也会让人停下。"],
         "learn from mistakes · reflect on · perseverance · tackle problems · grow up · lose heart"),
    ]

    ol_cards = []
    for i, (en, zh, stance, pts, words) in enumerate(outlines, 1):
        ol_cards.append(
            '<div class="en-outline"><div class="ol-h"><span class="ol-no">题 %d</span><b>%s</b></div>'
            '<p class="ol-zh">%s</p>'
            '<p class="ol-stance">%s</p>'
            '<ul class="ol-pts">%s</ul>'
            '<p class="ol-words"><span>可用表达</span>%s</p></div>'
            % (i, en, zh, stance, "".join("<li>%s</li>" % p for p in pts), words)
        )

    m4 = mod("M4", "预测题六道 · 提纲", "考场上换题不换骨架：每条都是「立场 + 2 理由 + 让步」", (
        '<p class="mf-memo-tip">下面 6 道题覆盖五个单元的话题和最常见的校园议论话题。每道题先用 3 分钟写出自己的立场句和 2 个理由，'
        '再对照提纲补全；考前至少对着其中 3 道口头说完整篇（每篇 2 分钟）。</p>'
        '<div class="en-outlines">' + "".join(ol_cards) + "</div>"
    ))

    # ------------------------------------------------------------ M5 自检 + 练习
    mistakes = [
        "<b>立场不明确 / 中途变节：</b>开头「both are important」，结尾又「only A matters」。保持一个主立场，让步只是承认对方合理。",
        "<b>理由和例子不是一回事：</b>举例要具体（<i>A student who works as a tutor learns to explain things clearly.</i>），不要再来一句大道理。",
        "<b>连接词堆砌或缺失：</b>通篇 <i>First, Second, Finally</i> 也能得基础分，但加上 <i>Moreover / Admittedly / As a result</i> 才有层次。",
        "<b>中式表达：</b>learn knowledge ✗ → acquire knowledge ✓；improve my English level ✗ → improve my English ✓；with the development of society 开头要扣题再用。",
        "<b>口语化 / 缩写：</b>don't, can't, kids, a lot of, stuff, get → 正式议论文用 cannot, children, many, things, obtain。",
        "<b>时态与主谓：</b>单三 -s、名词单复数、不可数名词（information, advice, progress, vocabulary, leisure）不加 s。",
        "<b>字数失控：</b>低于 120 词或超过 180 词都吃亏；每段写完数一下句数（3 / 5–7 / 2–3）。",
        "<b>抄题目凑字数：</b>开头照抄 prompt 的整句不算内容分；用自己的话改写题目（paraphrase）。",
    ]
    checks = [
        "第一段有清楚立场句（In my view, … / I would argue that …）",
        "主体段有 2 个理由，每个理由后面有解释或例子",
        "有让步句（Admittedly, … / Some may argue that …）并用 However 转回",
        "结尾重申立场，没有引入新理由",
        "字数在 120–180 之间（目标 155–170）",
        "每段都至少 2 句，没有一句话成段",
        "检查主谓一致、单复数、时态、冠词、拼写各一遍",
        "用到了 3–5 个高级结构（定语从句 / 非谓语 / 强调句 / 倒装 / not only…but also）",
        "没有 learn knowledge、improve my level 这类中式表达",
        "卷面整洁，段落之间空一行或首行缩进一致",
    ]
    checks_html = "".join(
        '<label class="chk"><input type="checkbox" data-check="w%d"><span>%s</span></label>' % (i + 1, c)
        for i, c in enumerate(checks)
    )

    m5 = mod("M5", "常见失分点 · 自检清单 · 写作练习区", "考场最后 3 分钟按清单倒着查", (
        '<div class="sect-h" id="writing-s5">八个最常见的失分点<span class="pgx">每条都对应一个可以直接改的习惯</span></div>'
        '<ul class="pit">' + "".join("<li>%s</li>" % x for x in mistakes) + "</ul>"
        + '<div class="sect-h" id="writing-s6">交卷前自检清单<span class="pgx">10 条 · 勾完再交</span></div>'
        + '<div class="en-checks">' + checks_html + "</div>"
        + '<div class="sect-h" id="writing-s7">写作练习区<span class="pgx">自动数字数 · 内容只存在本机</span></div>'
        + '<div class="en-draft">'
          '<div class="en-draft-h"><b>写一篇 120–180 词的议论文</b>'
          '<span class="draft-state" id="draftState">0 词 · 还差 120 词</span>'
          '<button class="qz-btn" type="button" id="draftClear">清空</button></div>'
          '<textarea id="draftBox" spellcheck="false" placeholder="从上面的预测题里任选一道，用 25 分钟写完：开头（背景 + 争议 + 立场）→ 主体（理由 1 + 例证，理由 2，让步反驳）→ 结尾（总结 + 建议）。&#10;&#10;写在这里会自动保存到本机浏览器，并实时统计字数。"></textarea>'
          '<div class="en-draft-f"><span id="draftHint">目标 155–170 词；120–180 之外会标红提醒。</span>'
          '<span class="draft-bar"><i id="draftBar"></i></span></div>'
          "</div>"
        + '<div class="mf-note ok"><b>怎么练最有效：</b>同一道题写两稿 —— 第一稿 25 分钟不看范文；对照范文后，'
          '用红笔改三处：一个更好的立场句、一个更有力的例子、一个连接词。第二稿只改这三处即可，不必整篇重写。</div>'
    ))

    inner = lead + m1 + m2 + m3 + m4 + m5
    return '<section class="unit mth" id="writing" data-unit="writing" data-title="写作 · 议论文">\n' + head + "\n" + qk + "\n" + inner + "\n</section>"
