# -*- coding: utf-8 -*-
"""总览、词汇、听力、阅读、翻译、冲刺计划。"""
import json
import os

from common import mod, unit_head, qk_block, ex_card, memo_table, fxgrp, bullets

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = json.load(open(os.path.join(HERE, "data.json"), encoding="utf-8"))
M2 = DATA["m2"]
TRANS = DATA["trans"]

UNITS = [
    (1, "College Life", "大学生活"),
    (2, "Understanding Relationships", "理解人际关系"),
    (4, "Leisure", "休闲与娱乐"),
    (5, "Language Learning", "语言学习"),
    (6, "Food and Culture", "食物与文化"),
]


# ====================================================================== 总览
def overview():
    kpis = [
        ("写作", "15 分 · <em>议论文</em>", "120–180 词；开头亮立场，主体两理由，结尾收束。建议 25–30 分钟。"),
        ("听力", "15 分 · <em>3 部分</em>", "News report / Conversation / Passage；难度与 U 校园 unit test、further listening 相当。"),
        ("单词和词组填空", "20 分 · <em>5 个单元</em>", "范围：Unit 1、2、4、5、6 的 Text A 单词与词组；可参照每单元课后 Use of Language 板块。"),
        ("阅读", "30 分 · <em>3 篇</em>", "1 篇完形填空或匹配题（10 题 × 1 分）+ 2 篇四选一阅读（每篇 5 题 × 2 分）。"),
        ("翻译", "20 分 · <em>各 10 分</em>", "中翻英：五篇 Text A 课文；英翻中：五篇 Text B 课文。"),
        ("范围", "<em>Unit 1 · 2 · 4 · 5 · 6</em>", "Unit 3（Holidays and Traditions）不在这次的五个单元内。"),
    ]
    kpi_html = '<div class="en-kpis">' + "".join(
        '<div class="mf-kpi"><div class="k">%s</div><div class="v">%s</div><div class="d">%s</div></div>' % it
        for it in kpis
    ) + "</div>"

    struct_rows = [
        ("一", "写作", "15", "1 篇", "议论文，120–180 词", "#writing", "议论文骨架 + 句型 + 4 篇范文"),
        ("二", "听力", "15", "3 部分", "News report、Conversation、Passage", "#listening", "三题型技巧 + 信号词 + 精听法"),
        ("三", "单词和词组填空", "20", "约 10–20 空", "Unit 1、2、4、5、6 的 Text A 单词和词组", "#vocab", "五单元词表 + 词形变化 + 自测 16 题"),
        ("四", "阅读", "30", "3 篇", "完形或匹配 10×1；四选一 2 篇 × 5×2", "#reading", "匹配/完形/四选一答题流程"),
        ("五", "翻译", "20", "2 段", "中翻英 10（Text A）+ 英翻中 10（Text B）", "#translation", "五步法 + 教材原题 5 篇 + 英译中 5 篇"),
    ]
    trs = "".join(
        '<tr><td><b>%s</b></td><td><b>%s</b></td><td><span class="en-score">%s</span></td><td>%s</td><td>%s</td><td><a class="qref" href="%s">%s</a></td></tr>' % r
        for r in struct_rows
    )
    struct_tbl = (
        '<table class="en-tbl struct"><colgroup><col style="width:6%%"><col style="width:14%%"><col style="width:8%%"><col style="width:11%%"><col style="width:30%%"><col style="width:31%%"></colgroup>'
        '<thead><tr><th>题号</th><th>题型</th><th>分值</th><th>题量</th><th>考什么</th><th>本页对应（点击直达）</th></tr></thead>'
        "<tbody>%s</tbody></table>" % trs
    )

    bars = [("写作", 15, "15 分"), ("听力", 15, "15 分"), ("单词和词组填空", 20, "20 分"), ("阅读", 30, "30 分"), ("翻译", 20, "20 分")]
    bars_html = '<div class="mf-bars">' + "".join(
        '<div class="mf-bar"><b>%s</b><span class="tr"><i style="width:%d%%"></i></span><span class="val">%s</span></div>' % (n, v, t)
        for n, v, t in bars
    ) + "</div>"

    texts_rows = [
        ("Unit 1", "College Life 大学生活",
         "How College Has Changed How I've Viewed Myself（Brandon Wolfe）",
         "What University Taught Me?（Beeth Trueman）",
         "成长与自我认知：从想当医生、踢球到转专业、接纳变化。"),
        ("Unit 2", "Understanding Relationships 人际关系",
         "Something from the Heart（David Zinman）",
         "How Writing 365 Thank-You Notes Helped Me Reconnect with What's Important in My Life",
         "父子之间说不出口的爱；用 365 张感谢卡重建联系。"),
        ("Unit 4", "Leisure 休闲与娱乐",
         "The History and Importance of Movies（电影的历史与价值）",
         "Text B（Work and Leisure 主题）",
         "电影不只是娱乐，也教育和塑造我们；休闲与工作的平衡。"),
        ("Unit 5", "Language Learning 语言学习",
         "Why I Taught Myself 20 Languages — and What I Learned about Myself in the Process（Timothy Doner）",
         "Three Amazing Stories of Language Learners Who Changed the World",
         "自学 20 种语言的方法与反思；语言学习者改变世界的故事。"),
        ("Unit 6", "Food and Culture 食物与文化",
         "The Food Chains That Link Us All",
         "Holding on to Heritage Before It Slips Away",
         "食物把人与人连在一起；在快餐时代守住饮食传统。"),
    ]
    text_tbl = (
        '<table class="en-tbl texts"><colgroup><col style="width:8%"><col style="width:18%"><col style="width:30%"><col style="width:26%"><col style="width:18%"></colgroup>'
        "<thead><tr><th>单元</th><th>主题</th><th>Text A（中译英 · 词汇题）</th><th>Text B（英译中）</th><th>一句话内容</th></tr></thead><tbody>"
        + "".join(
            "<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td><td>%s</td></tr>" % r for r in texts_rows
        )
        + "</tbody></table>"
    )

    steps = [
        ("第一轮 · 输入", "60% 的时间", "词汇 + 句型 + 翻译素材",
         ["背完 5 个单元的词汇表：先认识，再遮住右列自测（Unit 1、2、4、5、6）",
          "背 10 个词族（rely → reliance → reliable …）和 20 组升级替换",
          "背议论文三段骨架 + 每类 2 个句型",
          "把 4 篇范文读到能看着提纲复述"]),
        ("第二轮 · 输出", "30% 的时间", "写作 + 翻译动笔，不只看",
         ["限时 25 分钟写 2 篇议论文（从预测题里挑），写完用自检清单逐条改",
          "5 篇教材翻译原题：先自己译，再对照参考译文，把错处抄下来",
          "英译中 5 篇：先划主干再译，对照答案看断句差异",
          "词汇 16 题自测做到全对，错词回到词表重背"]),
        ("第三轮 · 套题", "10% 的时间", "用 U 校园保持听读手感",
         ["做 1–2 套 U 校园 unit test / further listening，按考试节奏听一遍",
          "做 2 篇四选一 + 1 篇匹配或完形，限时 35 分钟",
          "对照错题回本页找题型技巧",
          "考前一晚只看速查与检查清单"]),
    ]
    steps_html = '<div class="mf-steps">' + "".join(
        '<div class="mf-step"><div class="st-h"><b>%s</b><em>%s</em></div><p>%s</p><ul class="tight">%s</ul></div>'
        % (t, tm, g, "".join("<li>%s</li>" % x for x in lis))
        for t, tm, g, lis in steps
    ) + "</div>"

    head = unit_head("00", "考试情报", "总览 · 先弄清这张卷子", "依据：老师公布的《大学英语 A1/B1 期末考试题型及分数构成》· 范围锁定《领航大学英语 综合教程 1》Unit 1、2、4、5、6", "overview")
    inner = (
        '<p class="lead">先把试卷拆开看：总分 100，<b>写作 15 + 听力 15 + 单词和词组填空 20 + 阅读 30 + 翻译 20</b>。'
        '其中词汇和翻译两块的来源被老师锁死——<b>五个单元的 Text A / Text B</b>，范围明确，是投入产出比最高的部分；'
        '写作只考议论文，格式固定、可以提前准备；听力和阅读靠题型技巧与 U 校园原题保持手感。</p>'
        + mod("M1", "试卷结构一览", "题型、分值、题量与复习落点", kpi_html + struct_tbl
              + '<div class="sect-h" id="ov-s1">五道题各占多少分<span class="pgx">时间分配按分值走</span></div>'
              + bars_html
              + '<div class="callout ok"><p><b>时间建议（按 120 分钟卷面）：</b>写作 25–30′ → 听力（按播放节奏）→ 词汇填空 15′ → 阅读 30–35′ → 翻译 20′ → 检查 5′。'
                '如果听力放在最前，就按实际播放顺序，把写作与翻译的完整时间留出来，不要被阅读挤掉。</p></div>')
        + mod("M2", "范围：五个单元、十篇课文", "考什么、从哪来", text_tbl
              + '<div class="mf-note"><b>注意：</b>老师说词汇题「可参照课后的 Use of Language 板块复习」，说明题目大量落在 Text A 单词与词组的<b>搭配和词形变化</b>上；'
                '翻译则直接从中英/英中课文里取句子。因此复习时不要只背单词表，要把词放回课文句子和课后练习里记。</div>')
        + mod("M3", "三轮复习路线", "时间紧就按 6 : 3 : 1 分配", steps_html)
    )
    return '<section class="unit mth" id="overview" data-unit="overview" data-title="考试情报">\n' + head + "\n" + inner + "\n</section>"


# ====================================================================== 词汇
EXTRA = {
    1: [("actual", "adj.", "实际的；真实的"), ("appease", "v.", "安抚；平息"), ("consult", "v.", "咨询；请教（consult sb.）"),
        ("convince", "v.", "使信服；说服（convince sb. to do）"), ("desperate", "adj.", "极度渴望的；绝望的（be desperate to do）"),
        ("embrace", "v.", "拥抱；欣然接受（embrace change）"), ("emphasize", "v.", "强调（emphasize that …）"),
        ("incredibly", "adv.", "极其；难以置信地"), ("multiply", "v.", "成倍增加；繁殖"), ("overtake", "v.", "超过；赶上"),
        ("sustain", "v.", "遭受（伤害）；维持（sustain an injury）"), ("transfer", "v.", "转移；转学（transfer to）"),
        ("transition", "n.", "过渡；转变"), ("vulnerable", "adj.", "脆弱的；易受伤害的（be vulnerable to）")],
    2: [("affection", "n.", "喜爱；关爱"), ("appreciate", "v.", "感激；欣赏（appreciate doing）"), ("bond", "n.", "纽带；情感联系"),
        ("confide", "v.", "倾诉（confide in sb.）"), ("devoted", "adj.", "忠诚的；投入的（be devoted to）"),
        ("gratitude", "n.", "感激；感谢（out of gratitude）"), ("hospitable", "adj.", "好客的"), ("inspire", "v.", "激励；启发"),
        ("mutual", "adj.", "相互的；共同的"), ("sincere", "adj.", "真诚的"), ("sympathy", "n.", "同情"),
        ("generation", "n.", "一代人（generation gap 代沟）")],
    4: [("amateur", "n./adj.", "业余爱好者；业余的"), ("enthusiasm", "n.", "热情；热忱"), ("moderate", "adj.", "适度的；温和的"),
        ("refresh", "v.", "使恢复精神"), ("routine", "n.", "常规；作息（daily routine）"), ("spare", "adj.", "空闲的（spare time）"),
        ("unwind", "v.", "放松（from stress）"), ("workout", "n.", "锻炼；训练"), ("addicted", "adj.", "上瘾的（be addicted to）"),
        ("commitment", "n.", "投入；承诺"), ("distraction", "n.", "分心的事物"), ("endurance", "n.", "耐力"),
        ("passion", "n.", "热情；酷爱"), ("sedentary", "adj.", "久坐的"), ("sustainable", "adj.", "可持续的")],
    5: [("accent", "n.", "口音；腔调"), ("confidence", "n.", "信心；自信"), ("motivation", "n.", "动力；积极性"),
        ("native", "adj./n.", "本地的；母语的；本地人（native speaker）"), ("recall", "v.", "回想起；记起"), ("review", "v.", "复习；回顾"),
        ("acquisition", "n.", "习得；获得（language acquisition）"), ("absorbing", "adj.", "引人入胜的"), ("captivating", "adj.", "极具吸引力的"),
        ("profoundly", "adv.", "深刻地；极大地"), ("thought-provoking", "adj.", "发人深思的"), ("fascinate", "v.", "使着迷"),
        ("destination", "n.", "目的地"), ("immerse", "v.", "沉浸（immerse oneself in）"), ("strategy", "n.", "策略；方法")],
    6: [("authentic", "adj.", "正宗的；真实的"), ("nutritious", "adj.", "有营养的"), ("specialty", "n.", "特色菜；特产"),
        ("texture", "n.", "口感；质地"), ("vegetarian", "adj./n.", "素食的；素食者"), ("appetizing", "adj.", "开胃的；诱人的"),
        ("bland", "adj.", "清淡的；平淡无味的"), ("craving", "n.", "渴望；嘴馋"), ("delicacy", "n.", "美食；佳肴"),
        ("fermentation", "n.", "发酵"), ("hearty", "adj.", "丰盛的"), ("palatable", "adj.", "可口的"),
        ("pungent", "adj.", "味道浓烈的；辛辣的"), ("staple", "n.", "主食"), ("utensil", "n.", "餐具；用具"),
        ("season", "v.", "给……调味")],
}

EXTRA_PHRASES = {
    1: [("back and forth", "来回地"), ("come by", "得到；获得"), ("get to grips with", "认真应对；处理"),
        ("go through", "经历（艰难）"), ("on one's own", "独自地"), ("relate to", "与……产生共鸣")],
    2: [("open up to", "向……敞开心扉"), ("reach out to", "主动联系；伸出援手"), ("count on", "依靠；指望"),
        ("keep in touch", "保持联系")],
    4: [("make the most of", "充分利用"), ("be into", "热衷于"), ("once in a while", "偶尔"), ("kill time", "打发时间"),
        ("take up", "开始从事（爱好）"), ("work out", "锻炼；解决")],
    5: [("get by", "应付；过活"), ("keep at", "坚持做"), ("make progress", "取得进步"), ("pick up", "（不经意）学会；习得"),
        ("be afraid of", "害怕")],
    6: [("help oneself to", "随便吃"), ("take the flavour of", "吸收……的味道"), ("go well with", "与……很搭"),
        ("cut down on", "减少（摄入）"), ("be used to", "习惯于"), ("be made from", "由……制成")],
}

TA_WORDS = {
    1: [("grasp", "n./v.", "掌握；理解 · have a good grasp on"), ("homesick", "adj.", "想家的"), ("extroversion", "n.", "外向性格"),
        ("overtake", "v.", "超过；压过"), ("crippling", "adj.", "造成严重损害的"), ("intimidation", "n.", "恐吓；胆怯"),
        ("come by", "phr.", "得到；获得（friends were hard to come by）"), ("sustain", "v.", "遭受（伤病）（sustain a concussion）"),
        ("concussion", "n.", "脑震荡"), ("utterly", "adv.", "完全地"), ("vulnerable", "adj.", "愿意袒露脆弱的；易受伤的"),
        ("convince", "v.", "说服；使信服"), ("evaluate", "v.", "评估；评价"), ("pediatrician", "n.", "儿科医生"),
        ("disinterest", "n.", "冷淡；不感兴趣"), ("subpar", "adj.", "低于标准的"), ("pursuit", "n.", "追求；专业方向"),
        ("sophomore", "n.", "大二学生"), ("soul-searching", "n.", "深刻反省"), ("get to grips with", "phr.", "认真应对"),
        ("appease", "v.", "安抚；讨好"), ("on one's own", "phr.", "独自地"), ("embrace", "v.", "欣然接受；拥抱"),
        ("inevitability", "n.", "必然性")],
    2: [("significance", "n.", "重要性；意义"), ("flush", "v.", "（脸）发红"), ("pull up", "phr.", "（车）停下"),
        ("play out", "phr.", "发生；出现"), ("come down with", "phr.", "染上（小病）"), ("stretch out", "phr.", "躺下（休息）"),
        ("mumble", "v.", "嘟哝；含糊地说"), ("ceremony", "n.", "典礼；仪式"), ("seek out", "phr.", "找到；找出"),
        ("adept", "adj.", "熟练的；擅长的（be adept at）"), ("exhibit", "n.", "展览品；展览"), ("compared to", "phr.", "与……相比"),
        ("embarrassed", "adj.", "尴尬的；害羞的"), ("round", "n.", "巡视；一轮（make the rounds）"), ("condition", "n.", "健康状况"),
        ("failing", "n.", "弱点；缺点"), ("perspective", "n.", "视角；观点"), ("vanish", "v.", "消失"),
        ("insane", "adj.", "疯狂的；愚蠢的"), ("put sth on hold", "phr.", "推迟；搁置"), ("toss", "v.", "翻来覆去"),
        ("figure out", "phr.", "弄懂；弄清楚"), ("come to mind", "phr.", "浮现在脑海"), ("tighten", "v.", "（身体部位）发紧"),
        ("mist", "v.", "（眼睛）模糊")],
    4: [("exhausting", "adj.", "使人疲惫不堪的"), ("turn out", "phr.", "结果是；证明是"), ("entertain", "v.", "娱乐；使有兴趣"),
        ("take one's mind off", "phr.", "使不再想（烦恼）"), ("credit", "n.", "赞扬；认可（deserve credit）"), ("informative", "adj.", "提供有用信息的"),
        ("previously", "adv.", "以前；先前"), ("cope", "v.", "应付；处理（cope with）"), ("controversial", "adj.", "有争议的"),
        ("evolve", "v.", "逐渐演变"), ("bond", "v.", "建立信任关系"), ("make fun of", "phr.", "取笑；拿……开玩笑"),
        ("offensive", "adj.", "冒犯的；无礼的"), ("existence", "n.", "生活；存在"), ("look up to", "phr.", "尊敬；钦佩"),
        ("aspire", "v.", "渴望；有志于（aspire to）"), ("emotional", "adj.", "激起感情的；感人的"), ("address", "v.", "设法解决；处理"),
        ("live on", "phr.", "继续存在；继续活着"), ("dive into", "phr.", "投入；深入研究"), ("relish", "v.", "享受；从……获得乐趣"),
        ("drift", "v.", "不知不觉陷入；思绪游离"), ("creation", "n.", "创造；作品")],
}

CLOZE = [
    ("It took me about two weeks to ______ to the new campus life.", "adapt", "adapt to：适应。to 是介词，后接名词；这里 to 后接 campus life。", ""),
    ("She was ______ supported by her parents when she changed her major.", "incredibly", "修饰过去分词 supported 要用副词：incredible → incredibly。", "incredible"),
    ("What holds most students back is not ability but a lack of ______.", "confidence", "a lack of 后接名词；confident → confidence。", "confident"),
    ("Cantonese cooking is ______ than most people expect.", "milder", "than 提示比较级；mild → milder（a 后已有 than，前面用比较级）。", "mild"),
    ("Words ______ from a list are forgotten from a list.", "memorized", "过去分词作后置定语，表被动：memorize → memorized。", "memorize"),
    ("______ down on sugar changed how sweet everything else tastes.", "cutting", "动名词作主语，句首首字母大写：cut → cutting（cut down on 减少）。", "cut"),
    ("Her ______ with her notes made her popular among classmates.", "generosity", "形容词性物主代词 her 后接名词：generous → generosity。", "generous"),
    ("I have a ______ for quiet cafés rather than noisy ones.", "preference", "a preference for：对……的偏爱；prefer → preference。", "prefer"),
    ("Speaking with native speakers every day improved his ______.", "fluency", "his 后接名词：fluent → fluency。", "fluent"),
    ("A ______ diet matters more than any single “superfood”.", "balanced", "修饰 diet 用形容词；balance → balanced（a balanced diet 均衡饮食）。", "balance"),
]

CLOZE_P = [
    ("Do you ______ your roommates?", "get along with", "get along with sb.：与某人相处融洽。助动词 Do 后用原形。"),
    ("I ______ swimming when my knees started hurting.", "took up", "take up a hobby：开始从事某项爱好；从句是过去时，主句用过去式 took up。"),
    ("I ______ this word three times this week, so I finally learned it.", "came across", "come across：偶然遇到；this week 是过去发生的事，用过去式 came across。"),
    ("I ______ spicy food, so this dish tastes mild to me.", "am used to", "be used to sth.：习惯于（≠ used to do 过去常常）；主语 I，用 am used to。"),
    ("It took me a few weeks to ______ at college.", "settle in", "settle in：安顿下来、适应新环境。to 后接动词原形。"),
    ("I can ______ the characters in this novel — they remind me of my own father.", "relate to", "relate to：与……产生共鸣；can 后用原形。"),
]

FORM_ROWS = [
    ("rely v. 依靠", "reliance n. 依靠 ｜ reliable adj. 可靠的 ｜ reliably adv. ｜ <b>unreliable</b> adj. 不可靠的"),
    ("prefer v. 更喜欢", "preference n. 偏爱 ｜ preferable adj. 更可取的"),
    ("enthusiasm n. 热情", "enthusiastic adj. 热情的 ｜ enthusiastically adv."),
    ("comfort n./v. 舒适；安慰", "comfortable adj. 舒适的 ｜ comfortably adv. ｜ <b>uncomfortable</b> adj. 不舒服的"),
    ("confidence n. 信心", "confident adj. 自信的 ｜ confidently adv. ｜ <b>unconfident</b> adj. 不自信的"),
    ("fluent adj. 流利的", "fluency n. 流利 ｜ fluently adv."),
    ("memorize v. 记住", "memory n. 记忆 ｜ memorable adj. 难忘的"),
    ("progress n./v. 进步", "progressive adj. 渐进的；进步的 ｜ progressively adv."),
    ("nutrition n. 营养", "nutritious adj. 有营养的 ｜ nutritional adj. 营养（学）的"),
    ("relax v. 放松", "relaxation n. 放松 ｜ relaxed adj. 感到放松的 ｜ relaxing adj. 令人放松的"),
    ("occupy v. 占用", "occupation n. 职业；占用 ｜ occupied adj. 忙碌的"),
    ("energy n. 能量", "energetic adj. 精力充沛的 ｜ energetically adv."),
    ("generous adj. 慷慨的", "generosity n. 慷慨 ｜ generously adv."),
    ("reliable adj. 可靠的（＝可依靠的）", "rely v. 依靠 ｜ reliance n. 依靠 ｜ reliability n. 可靠性"),
    ("embarrass v. 使尴尬", "embarrassed adj. 感到尴尬的 ｜ embarrassing adj. 令人尴尬的 ｜ embarrassment n. 尴尬"),
    ("vary v. 变化", "various adj. 各种各样的 ｜ variety n. 多样性；种类 ｜ variable adj. 可变的"),
    ("succeed v. 成功", "success n. 成功 ｜ successful adj. 成功的 ｜ successfully adv."),
    ("decide v. 决定", "decision n. 决定 ｜ decisive adj. 决定性的"),
    ("harm v./n. 伤害", "harmful adj. 有害的 ｜ harmless adj. 无害的"),
    ("contribute v. 贡献；促成", "contribution n. 贡献 ｜ contributor n. 贡献者"),
]

SUFFIX_ROWS = [
    ("动词 → 名词", "-tion / -sion（-action, -sion）：contribution, decision ｜ -ment：development, argument ｜ -ance / -ence：reliance, confidence, preference ｜ -ity：generosity, fluency?（fluency 为 -cy）"),
    ("形容词 → 副词", "一般 +ly：incredibly, closely ｜ 辅音 + y 变 i + ly：easily, happily ｜ 去 e + y：truly"),
    ("形容词 → 名词", "-ness：happiness, awareness ｜ -ty：reliability ｜ -ce：confidence, patience"),
    ("名词 / 动词 → 形容词", "-ful：helpful, harmful ｜ -less：helpless, careless ｜ -ous：generous ｜ -ive：supportive, creative ｜ -able / -ible：reliable, comparable ｜ -al：emotional, cultural"),
    ("否定前缀", "un-：uncomfortable, unreliable ｜ in-/im-/il-/ir-：incredible, impossible ｜ dis-：dishonest ｜ non-"),
]


def vocab():
    head = unit_head("02", "单词和词组填空", "20 分 · 五单元 Text A 单词与词组",
                     "范围：Unit 1、2、4、5、6 的 Text A 课文单词和词组　·　可参照每单元课后 Use of Language 板块　·　词表可搜索、可遮住右列自测", "vocab")

    qk = qk_block(
        "vocab",
        [
            '<b>三步做题：</b>① 看空格位置判词性（名词 / 动词 / 形容词 / 副词）；② 看句意和搭配定词义；③ 检查形式（时态、语态、单复数、比较级、动名词）。',
            '<b>主谓一致与形式：</b>横线前是 have / has / be / should / to，答案的形态完全不同；词库给的原形通常要变形（如 memorize → memorized，cut → cutting，mild → milder）。',
            '<b>短语优先看介词：</b>get along <b>with</b>、be used <b>to</b>、come across、cut down <b>on</b>、relate <b>to</b> —— 介词是固定搭配的一部分，不能改。',
        ],
        [
            '<b>只背中文不记搭配：</b>考试考的是「词 + 介词 / 句型」，只记释义会卡在选词上（如 confide <i>in</i>，appreciate <i>doing</i>）。',
            '<b>忘了变形：</b>词库给原形，横线处常要填过去式、过去分词、动名词、副词、名词或比较级。',
            '<b>混淆形近词：</b>acquaintance（熟人）/ acquaintance 拼写；sympathy（同情）/ symphony（交响乐）；dessert（甜点）/ desert（沙漠）等要单独记。',
        ],
        [
            ("五单元核心词 + 短语", "可搜索 / 遮住自测"),
            ("词块补充 + Text A 重点词", "按单元分组"),
            ("词形变化 + 词族", "20 组"),
            ("互动自测 16 题", "自动判分"),
        ],
        "2–3 天",
    )

    lead = ('<p class="lead">词汇题 20 分，是全卷最「可控」的分数：范围就是五个单元的 Text A 课文单词和词组，'
            '老师也提示可参照课后 <b>Use of Language</b> 板块复习。这一章按四层来准备：'
            '<b>五单元主题核心词 → 高频短语 → 词形变化 → 互动自测</b>。词表可以搜索，也可以点「遮住右列自测」逐行默写。'
            '最后提醒一句：下面词表把 <b>主题核心词</b> 与 <b>已核实的 Text A 重点词（Unit 1 / 2 / 4）</b> 都放进来了，'
            '但最终范围仍以教材每单元 Text A 后的 Words and Phrases 栏和老师划的重点为准，考前请对照课本词表查漏补缺。</p>')

    # ---- M1 策略 + 词形变化
    steps_cards = (
        '<div class="en-grid3">'
        '<div class="mf-card"><h5>① 先定词性</h5><ul>'
        '<li>冠词 / 形容词 / 物主代词后 → 名词：<i>a lack of confidence</i></li>'
        '<li>be / seem / feel / taste 后或修饰名词 → 形容词：<i>a balanced diet</i></li>'
        '<li>修饰动词 / 形容词 / 整句 → 副词：<i>incredibly difficult</i></li>'
        '<li>have / has / be + 过去分词 → 完成时或被动：<i>have memorized</i></li>'
        '</ul></div>'
        '<div class="mf-card"><h5>② 再看搭配</h5><ul>'
        '<li>动词 + 介词：<i>adapt to, get along with, be used to, cut down on</i></li>'
        '<li>形容词 + 介词：<i>be fluent in, be vulnerable to, be addicted to</i></li>'
        '<li>固定句型：<i>It takes sb. time to do sth. / the more …, the more …</i></li>'
        '<li>动名词作主语 / 宾语：<i>Cutting down on sugar changed …</i></li>'
        '</ul></div>'
        '<div class="mf-card"><h5>③ 最后查形式</h5><ul>'
        '<li>时态：过去式 / 过去分词 / 现在分词（不规则动词要背）</li>'
        '<li>单复数：可数名词的 -s；不可数名词（progress, information, advice, vocabulary, leisure）不加 s</li>'
        '<li>比较级：than 前面用 -er / more …</li>'
        '<li>拼写：双写辅音（stopped）、去 e（making）、y 变 i（easily）</li>'
        '</ul></div>'
        '</div>'
    )

    form_tbl = '<table class="en-tbl form"><colgroup><col style="width:30%"><col style="width:70%"></colgroup><thead><tr><th>基础词</th><th>词族（名词 · 形容词 · 副词 · 反义）</th></tr></thead><tbody>' + "".join(
        '<tr><td class="fn">%s</td><td>%s</td></tr>' % r for r in FORM_ROWS
    ) + "</tbody></table>"

    suffix_tbl = '<table class="en-tbl form"><colgroup><col style="width:30%"><col style="width:70%"></colgroup><thead><tr><th>方向</th><th>常见后缀 / 例词</th></tr></thead><tbody>' + "".join(
        '<tr><td class="fn">%s</td><td>%s</td></tr>' % r for r in SUFFIX_ROWS
    ) + "</tbody></table>"

    m1 = mod("M1", "做题步骤与词形变化", "词形变化是 20 分里最固定的送分点", (
        steps_cards
        + '<div class="sect-h" id="vocab-s1">词族表：一个词根记一串（20 组）<span class="pgx">对应 Text A 高频词</span></div>'
        + form_tbl
        + '<div class="sect-h" id="vocab-s2">词形变化规则速查<span class="pgx">判断方向 + 拼写细节</span></div>'
        + suffix_tbl
    ))

    # ---- M2 词汇总表
    unit_meta = {1: ("College Life", "大学生活", "how college changed me; adapt, transition, embrace change"),
                 2: ("Understanding Relationships", "理解人际关系", "gratitude, trust, reliable, get along with"),
                 4: ("Leisure", "休闲与娱乐", "movies, hobbies, unwind, take up, spare time"),
                 5: ("Language Learning", "语言学习", "fluency, memorize, come across, make progress"),
                 6: ("Food and Culture", "食物与文化", "cuisine, flavour, recipe, be used to, cut down on")}

    groups = []
    for n, en, zh in UNITS:
        d = M2[str(n)]
        er = []
        for w in d["words"]:
            pos = '<span class="pos">%s</span>' % w["pos"]
            ipa = '<span class="ipa">%s</span>' % w["ipa"] if w.get("ipa") else ""
            ex = '<span class="en-ex">%s <i>%s</i></span>' % (w["ex"], w["exzh"])
            er.append(("<b>%s</b> %s %s" % (w["w"], pos, ipa), w["zh"] + ex))
        pr = []
        for p in d["phrases"]:
            pr.append(("<b>%s</b>" % p["p"], p["zh"] + '<span class="en-ex">%s</span>' % p["ex"]))
        xr = [("<b>%s</b> <span class=\"pos\">%s</span>" % (w, pos), mean) for w, pos, mean in EXTRA[n]]
        phr = [("<b>%s</b>" % p, z) for p, z in EXTRA_PHRASES[n]]
        lps = ""
        for lp in d["lps"]:
            lps += '<div class="en-lp"><b>%s</b><p>%s</p><p class="en-lp-eg">%s</p></div>' % (lp["t"], lp["zh"], lp["eg"])
        inner = (
            '<h5 class="voc-head">核心词 · 8</h5>' + memo_table(er, "30%", "70%")
            + '<h5 class="voc-head">核心短语 · 4 + 补充 ' + str(len(phr)) + '</h5>' + memo_table(pr + phr, "30%", "70%")
            + '<h5 class="voc-head">词库补充 · ' + str(len(xr)) + '</h5>' + memo_table(xr, "30%", "70%")
            + '<h5 class="voc-head">语言点 · 2</h5>' + lps
        )
        groups.append(('vocab-u%d' % n, 'Unit %d · %s　%s' % (n, en, zh), unit_meta[n][2], inner))

    # Text A 重点词摘录
    ta_html = (
        '<p class="mf-memo-tip">下面三组是已经核对过的 <b>Text A 课文重点词</b>（Unit 1 来自课文原文，Unit 2 / 4 来自课文重点词语释义）。'
        'Unit 5 / 6 的 Text A 重点词请对照教材 Words and Phrases 栏补齐。</p>'
    )
    for n in (1, 2, 4):
        rows = [("<b>%s</b> <span class=\"pos\">%s</span>" % (w, pos), mean) for w, pos, mean in TA_WORDS[n]]
        ta_html += '<h5 class="voc-head">Unit %d · Text A 重点词（%d 个）</h5>' % (n, len(rows)) + memo_table(rows, "30%", "70%")
    groups.append(('vocab-ta', '附 · Text A 重点词摘录', 'Unit 1 / 2 / 4 · 已核实', ta_html))

    memo_html = ""
    for gid, title, note, inner in groups:
        memo_html += '<div class="fxgrp" id="%s"><h4>%s<em>%s</em></h4>%s</div>\n' % (gid, title, note, inner)

    m2 = mod("M2", "五单元词汇总表", "可搜索、可遮住右列自测；先认词，再默写，最后放回句子", (
        '<div class="mf-tools">'
        '<input id="mfMemoQ" type="search" placeholder="搜词：adapt、get along、insane、偶倍奇零…" autocomplete="off" aria-label="搜索词汇">'
        '<span class="cnt" id="mfMemoMeta">共 0 条</span>'
        '<button class="qz-btn" id="mfMemoClear" type="button" hidden>清空</button>'
        '<button class="qz-btn" id="mfVeilBtn" type="button" aria-pressed="false">遮住右列自测</button>'
        '</div>'
        '<p class="mf-memo-tip">「遮住右列自测」会把右列释义与例句模糊掉，鼠标移到某一行（或点一下该格）才显示：先心里默写词义和搭配，再核对。</p>'
        '<div id="memoWrap">' + memo_html + '</div>'
        '<div class="mf-empty" id="mfMemoEmpty" hidden>没有匹配的词条，换个关键词（英文或中文）试试。</div>'
    ))

    # ---- M3 自测
    clz = []
    for i, (sent, ans, expl, hint) in enumerate(CLOZE, 1):
        h = '<span class="clz-hint">（%s）</span>' % hint if hint else ""
        q = sent.replace("______", '<input class="clz-in" type="text" autocomplete="off" spellcheck="false" data-ans="%s" aria-label="第 %d 空">' % (ans, i)) + h
        clz.append('<div class="clz-item"><span class="clz-n">%d</span><div class="clz-body"><p class="clz-q">%s</p><p class="clz-exp" hidden>%s</p></div></div>' % (i, q, expl))
    clz2 = []
    for j, (sent, ans, expl) in enumerate(CLOZE_P, 11):
        q = sent.replace("______", '<input class="clz-in" type="text" autocomplete="off" spellcheck="false" data-ans="%s" aria-label="第 %d 空">' % (ans, j))
        clz2.append('<div class="clz-item"><span class="clz-n">%d</span><div class="clz-body"><p class="clz-q">%s</p><p class="clz-exp" hidden>%s</p></div></div>' % (j, q, expl))

    m3 = mod("M3", "词汇自测 · 16 题", "10 题词形变化 + 6 题短语填空；写完整答案后点检查", (
        '<div class="en-bank"><b>短语词库（11–16 题）</b>'
        '<i>settle in</i> · <i>get along with</i> · <i>take up</i> · <i>come across</i> · <i>be used to</i> · <i>relate to</i></div>'
        '<div class="clz" id="clzBox">'
        '<h5 class="voc-head">一、用所给词的适当形式填空</h5>' + "".join(clz)
        + '<h5 class="voc-head">二、从短语词库中选短语，用适当形式填空</h5>' + "".join(clz2)
        + '</div>'
        '<div class="clz-bar">'
        '<button class="qz-btn qz-on" type="button" id="clzCheck">检查答案</button>'
        '<button class="qz-btn" type="button" id="clzShow">显示答案</button>'
        '<button class="qz-btn" type="button" id="clzReset">重做</button>'
        '<span class="clz-score" id="clzScore">还没检查</span>'
        '</div>'
        '<div class="mf-note"><b>检查规则：</b>忽略大小写与首尾空格，标点自动忽略；「am used to / I\'m used to」都算对。'
          '做错的题把解析读一遍，再回到上面的词表找到该词所在行。</div>'
    ))

    inner = lead + m1 + m2 + m3
    return '<section class="unit mth" id="vocab" data-unit="vocab" data-title="单词和词组填空">\n' + head + "\n" + qk + "\n" + inner + "\n</section>"


# ====================================================================== 听力
def listening():
    head = unit_head("03", "听力", "15 分 · News report / Conversation / Passage",
                     "三部分：News report、Conversation、Passage　·　难度与 U 校园 unit test、further listening 相当　·　技巧 + 信号词 + 精听法", "listening")
    qk = qk_block(
        "listening",
        [
            '<b>提前读题：</b>播放前把选项的关键词圈出来（人名、数字、时间、地点、动词），预判这段在讲什么、要听哪一类信息。',
            '<b>抓信号词：</b>but / however / actually / in fact 后面常是答案；first / another / finally 标出列举；because / so / as a result 标出因果。',
            '<b>新闻首句最重要：</b>News report 的第一句通常给出「谁、做了什么、什么时候、在哪里」，答案常在前三句。',
        ],
        [
            '<b>听到原词就选：</b>正确选项常是同义改写；原词出现的地方有时恰恰是被否定、被转折的内容。',
            '<b>一个词卡住就停：</b>听力只放一遍（或固定遍数），错过一题立刻跟上下一题，不要回头想。',
            '<b>数字题只记数字不记对象：</b>要记「谁 + 数字 + 时间」三件套；出现多个数字时，but / instead / originally 用来排除干扰项。',
        ],
        [
            ("News report", "首句 + 数字 / 原因"),
            ("Conversation", "身份 + 态度 + 建议"),
            ("Passage", "主题句 + 顺序出题"),
            ("复习来源", "U 校园 unit test / further listening"),
        ],
        "每天 20 分钟",
    )

    lead = ('<p class="lead">听力 15 分，题型明确：<b>News report、Conversation、Passage</b>，难度和 U 校园里的 unit test、further listening 差不多。'
            '这意味着不需要额外找难题——把 U 校园里对应单元的听力题按「精听法」吃透，比盲听十套更有效。'
            '下面先讲三部分各自的出题规律，再给信号词与场景词表，最后是三遍精听法。</p>')

    def tcard(title, tag, items):
        return ('<div class="mf-card"><h5>%s <span class="en-tag">%s</span></h5><ul>%s</ul></div>'
                % (title, tag, "".join("<li>%s</li>" % x for x in items)))

    m1 = mod("M1", "三部分出题规律", "先知道每部分要听什么，再谈技巧", (
        '<div class="en-grid3">'
        + tcard("News report", "新闻", [
            "首句原则：第一句（甚至前两词）给出主旨，常考「发生了什么」。",
            "倒金字塔：最重要信息在前，细节在后；后面的补充信息出细节题。",
            "数字与身份：人数、金额、时间、百分比的升降；名词前常带同位语解释身份。",
            "常见考点：原因（because / due to / after）、结果（as a result / leading to）、计划与决定（will / plans to）。",
            "时态：新闻多用现在完成时与被动语态（has been arrested, were injured）。",
        ])
        + tcard("Conversation", "对话", [
            "先判关系与场景：同学 / 室友 / 师生 / 店员与顾客 / 面试；称呼与语气会提示关系。",
            "问「男生 / 女生 说了什么 / 建议什么」：听人称与建议句（You should … / Why don't you … / How about …）。",
            "态度题听语气与副词：actually / honestly / to be honest 后面常是真实态度。",
            "转折否定是高频答案：I'd love to, but … / I'm afraid … / Not exactly …。",
            "数字题常要计算：half, twice, a third, 20% off, by Friday。",
        ])
        + tcard("Passage", "短文", [
            "首句定主题；结尾常有总结或建议（so / in short / the key is）。",
            "顺序出题：题目顺序一般与短文叙述顺序一致。",
            "列举题听标志词：first, second, another, also, finally；记开头字母即可。",
            "因果与建议：because, since, that's why, should, it is important to。",
            "数字与地名：边听边在选项旁做标记，不要等听完再回忆。",
        ])
        + "</div>"
    ))

    sig_rows = [
        ("转折（答案在后）", "but, however, actually, in fact, to be honest, although, though, instead"),
        ("因果", "because, since, as, so, therefore, that's why, as a result, due to, lead to"),
        ("列举 / 顺序", "first, firstly, to begin with, second, another, also, finally, last but not least"),
        ("举例", "for example, for instance, such as, like, take … as an example"),
        ("建议 / 请求", "You should …, Why don't you …, How about …, I'd suggest …, Could you …?"),
        ("同意 / 不同意", "Exactly. / Absolutely. / I agree. ｜ I'm afraid not. / Not really. / I doubt it."),
        ("强调", "the key / most important thing is …, remember …, don't forget …, especially"),
        ("计划 / 变更", "plan to, intend to, be going to ｜ change one's mind, put off, cancel, reschedule"),
        ("数字 / 比较", "half, twice, three times, percent, increase by / to, decrease, 20% off, double"),
    ]
    sig_tbl = '<table class="en-tbl sent"><colgroup><col style="width:24%"><col style="width:76%"></colgroup><thead><tr><th>功能</th><th>听到这些词要警觉</th></tr></thead><tbody>' + "".join(
        '<tr><td class="fn">%s</td><td class="sen">%s</td></tr>' % r for r in sig_rows
    ) + "</tbody></table>"

    scen = [
        ("校园学习", "campus, dorm, lecture, tutorial, seminar, assignment, deadline, midterm, scholarship, tutor, faculty, library"),
        ("求职实践", "internship, part-time job, interview, resume, application, qualification, promotion, colleague, career"),
        ("休闲生活", "leisure, hobby, workout, gym, outdoor, unwind, take up, spare time, once in a while"),
        ("出行购物", "reservation, flight, delay, board, checkout, discount, refund, receipt, appointment, budget"),
        ("饮食文化", "cuisine, recipe, ingredient, flavour, mild, spicy, nutritious, vegetarian, specialty, takeaway"),
        ("健康心情", "symptom, injury, stress, anxiety, exhausted, unwind, cope with, get over, be addicted to, balance"),
    ]
    scen_tbl = '<table class="en-tbl form"><colgroup><col style="width:18%"><col style="width:82%"></colgroup><thead><tr><th>场景</th><th>高频词</th></tr></thead><tbody>' + "".join(
        '<tr><td class="fn">%s</td><td class="en-voc">%s</td></tr>' % r for r in scen
    ) + "</tbody></table>"

    m2 = mod("M2", "信号词与场景词", "听到信号词，答案通常就在下一句", (
        '<div class="sect-h" id="listening-s1">信号词：听到就要警觉<span class="pgx">转折 / 因果 / 建议 / 数字</span></div>' + sig_tbl
        + '<div class="sect-h" id="listening-s2">场景高频词<span class="pgx">与五个单元话题对应</span></div>' + scen_tbl
    ))

    m3 = mod("M3", "三遍精听法 · 用 U 校园原题", "一套题做三遍，比做三套新题有用", (
        '<div class="mf-steps">'
        '<div class="mf-step"><div class="st-h"><b>第一遍 · 限时做题</b><em>不暂停、不回放</em></div>'
        '<p>按考试节奏一次听完，做完立刻对答案，只标记对错，不急着看原文。</p>'
        '<ul class="tight"><li>做题前先扫选项，圈关键词</li><li>没听清的题先猜一个，不停留</li><li>记录错题题号</li></ul></div>'
        '<div class="mf-step"><div class="st-h"><b>第二遍 · 对照原文</b><em>找到答案句</em></div>'
        '<p>逐题回到原文听答案句，圈出答案改写的地方（同义替换）。</p>'
        '<ul class="tight"><li>原词 vs 同义改写，把对应写在一起</li><li>标出干扰项错在哪：偷换、反向、无中生有</li><li>生词查一遍，只记「会影响听力的词」</li></ul></div>'
        '<div class="mf-step"><div class="st-h"><b>第三遍 · 纯听复盘</b><em>不看原文</em></div>'
        '<p>一周后再裸听一遍，要求能听出每题的答案句与信号词。</p>'
        '<ul class="tight"><li>能听出 but / however / because 之后的答案</li><li>能跟上 85% 以上即可，不追求每个词</li><li>把反复听不出的词抄进小本子</li></ul></div>'
        '</div>'
        '<div class="mf-note ok"><b>复习节奏：</b>考前两周每天 20–30 分钟：一天做 1 套 unit test（第一遍 + 第二遍），第二天裸听同一套（第三遍）并整理生词。'
        '重点练 <b>Unit 1、2、4、5、6</b> 对应的听力主题——校园、关系、休闲、语言学习、饮食。</div>'
    ))

    inner = lead + m1 + m2 + m3
    return '<section class="unit mth" id="listening" data-unit="listening" data-title="听力">\n' + head + "\n" + qk + "\n" + inner + "\n</section>"


# ====================================================================== 阅读
def reading():
    head = unit_head("04", "阅读", "30 分 · 完形/匹配 10 分 + 四选一 20 分",
                     "1 篇完形填空或匹配题（10 题 × 1 分）　+　2 篇四选一阅读（每篇 5 题 × 2 分）　·　建议 30–35 分钟", "reading")
    qk = qk_block(
        "reading",
        [
            '<b>先看题干再看文章：</b>四选一和匹配题都先读题干、圈定位词（人名、数字、大写词、特殊名词），带着问题回去找，不逐词通读。',
            '<b>答案在同义改写里：</b>原文很少和正确选项用同一个词；同义替换（important → vital，likely → tend to）就是答案，原词复现反而要小心。',
            '<b>一题只信一句：</b>细节题定位到句，推理题定位到句 ± 1 句，不要用常识或全文印象代替原文。',
        ],
        [
            '<b>匹配题重复选同一段：</b>先做含专有名词 / 数字的题，已确定的段落做记号；但有些题确实会对应同一段。',
            '<b>完形只看空格所在句：</b>要看上下句的逻辑（but / because / for example），以及空格前后的词性与搭配。',
            '<b>主旨题被细节带偏：</b>主旨看首尾段和每段首句，不要用某一个例子概括全文。',
        ],
        [
            ("匹配 / 完形", "10 分 · 10 题"),
            ("四选一", "20 分 · 2 篇"),
            ("五类题型", "细节 / 主旨 / 推理 / 词义 / 态度"),
            ("错误选项", "五类陷阱"),
        ],
        "每天 2 篇",
    )

    lead = ('<p class="lead">阅读 30 分，是分值最高的题型：一篇完形填空<b>或</b>匹配题（10 题 × 1 分）+ 两篇四选一（每篇 5 题 × 2 分）。'
            '注意：完形和匹配是「二选一」，考前都要练，考场看到哪种用哪种的流程。阅读的核心不是词汇量，而是'
            '<b>定位 + 同义替换 + 排除</b>；把这三步练成固定动作，速度会快很多。</p>')

    m1 = mod("M1", "三种题型怎么下手", "匹配 / 完形 / 四选一，各有固定流程", (
        '<div class="en-grid3">'
        '<div class="mf-card"><h5>匹配题（信息匹配）<span class="en-tag">10 题</span></h5><ul>'
        '<li><b>先读题干，不看文章：</b>圈出定位词——人名、机构、数字、年份、专有名词、特殊表述。</li>'
        '<li><b>回文扫读：</b>带着定位词快速扫段落，找到同义改写就停，核对整句再选。</li>'
        '<li><b>先易后难：</b>先做含大写词 / 数字的题；没有定位词的题最后做。</li>'
        '<li><b>看段首尾句：</b>段落大意题看首句 / 尾句，不看细节。</li>'
        '<li><b>标记已用段落：</b>段落题通常不可重复；题目若说明「可重复」则另说。</li>'
        '</ul></div>'
        '<div class="mf-card"><h5>完形填空（选词填空）<span class="en-tag">10 题</span></h5><ul>'
        '<li><b>首句定主题：</b>第一句一般完整，读它把握文章方向。</li>'
        '<li><b>词性优先：</b>先判断空格要名词 / 动词 / 形容词 / 副词；词库里先按词性分组。</li>'
        '<li><b>搭配与逻辑：</b>看前后介词、动词搭配；看 but / because / however 判断正反。</li>'
        '<li><b>复现：</b>同一话题的词常在后文重复出现（同义词、上下义词），可以反向确认。</li>'
        '<li><b>先填有把握的：</b>确定一个划掉一个，缩小剩余词库。</li>'
        '</ul></div>'
        '<div class="mf-card"><h5>四选一阅读<span class="en-tag">2 篇 × 5 题</span></h5><ul>'
        '<li><b>先题干后文章：</b>读 5 个题干（不读选项），圈定位词，标好题号顺序。</li>'
        '<li><b>顺序出题：</b>题目顺序与原文顺序基本一致，用上一题的定位点往下找。</li>'
        '<li><b>定位 ± 1 句：</b>找到原文依据句，答案就在它或上下句里。</li>'
        '<li><b>用原文改写比对选项：</b>选出与原文意思一致、语气不过头的那个。</li>'
        '<li><b>排除法：</b>先删绝对化、无中生有、反向、偷换概念的选项。</li>'
        '</ul></div>'
        '</div>'
    ))

    qtypes = [
        ("细节题", "What / Why / How + 关键词；According to the passage…", "回文定位，比对同义改写；答案一定有原文依据。"),
        ("主旨题", "main idea / best title / mainly about", "看首段、尾段、各段首句；选项要覆盖全文，不能只覆盖一个例子。"),
        ("推理题", "infer / imply / learn from / suggest", "定位句 ± 1 句做合理推断；不要推远、不要加常识。"),
        ("词义题", "The word \"…\" in Para. X most probably means", "看上下文：并列、对比、因果、举例；用代词指代和感情色彩判断。"),
        ("态度题", "attitude / view / tone", "找评价性形容词、副词和情态动词；作者态度一般明确（支持 / 反对 / 担忧 / 客观）。"),
    ]
    qt_tbl = '<table class="en-tbl sent"><colgroup><col style="width:14%"><col style="width:38%"><col style="width:48%"></colgroup><thead><tr><th>题型</th><th>题干标志</th><th>做法</th></tr></thead><tbody>' + "".join(
        '<tr><td class="fn">%s</td><td class="sen">%s</td><td>%s</td></tr>' % r for r in qtypes
    ) + "</tbody></table>"

    traps = [
        ("无中生有", "选项内容原文没说，或把常识当原文。", "回原文找依据，找不到就排除。"),
        ("偷换概念", "把 A 的属性按到 B 身上，或把「部分」说成「全部」。", "核对主语、范围词（all / some / always / never）。"),
        ("过度推理", "从原文一小步推到很大一步。", "推理题答案也要「很近」；绝对化选项（only, must）慎选。"),
        ("正话反说 / 反向", "原文说 decline，选项说 increase；原文说 some，选项说 none。", "圈出否定词、比较方向、趋势词。"),
        ("张冠李戴", "把作者观点说成别人的观点，或把过去的事说成现在。", "看清说话人与时间（researchers believe / in the past）。"),
    ]
    trap_tbl = '<table class="en-tbl sent"><colgroup><col style="width:16%"><col style="width:42%"><col style="width:42%"></colgroup><thead><tr><th>错误类型</th><th>表现</th><th>怎么防</th></tr></thead><tbody>' + "".join(
        '<tr><td class="fn">%s</td><td class="sen">%s</td><td>%s</td></tr>' % r for r in traps
    ) + "</tbody></table>"

    syn_rows = [
        ("important", "vital / crucial / significant / essential"),
        ("likely to", "tend to / be inclined to / have a tendency to"),
        ("show", "demonstrate / indicate / reveal / illustrate"),
        ("believe", "argue / hold the view that / maintain"),
        ("because of", "due to / owing to / as a result of"),
        ("solve", "address / tackle / cope with"),
        ("more and more", "an increasing number of / increasingly"),
        ("disadvantage", "drawback / downside / weakness"),
        ("benefit from", "profit from / gain from"),
        ("in the past", "previously / traditionally / used to"),
        ("now", "currently / nowadays / at present"),
        ("difficult", "challenging / tough / demanding"),
    ]
    syn_tbl = '<table class="en-tbl up"><colgroup><col style="width:30%"><col style="width:70%"></colgroup><thead><tr><th>原文常见词</th><th>选项里的同义改写</th></tr></thead><tbody>' + "".join(
        '<tr><td class="fn">%s</td><td class="sen">%s</td></tr>' % r for r in syn_rows
    ) + "</tbody></table>"

    time_tbl = (
        '<div class="mf-steps">'
        '<div class="mf-step"><div class="st-h"><b>匹配 / 完形</b><em>10–12 分钟</em></div><p>10 题 × 1 分，做完就过，不恋战。</p></div>'
        '<div class="mf-step"><div class="st-h"><b>四选一 · 每篇</b><em>8–9 分钟</em></div><p>5 题 × 2 分：先题干后文章，定位 → 比对 → 排除。</p></div>'
        '<div class="mf-step"><div class="st-h"><b>检查</b><em>3–4 分钟</em></div><p>核对答题卡顺序、主旨题和不确定的题。</p></div>'
        '</div>'
        '<div class="mf-note ok"><b>怎么练：</b>用 U 校园或四级阅读题练手，重点按上面的流程做「先题干后文章」，不要一上来就通读全文。'
          '做完一套要回答三个问题：每道错题定位词是什么？正确选项怎么改写的？错选项属于哪类陷阱？</div>'
    )

    m2 = mod("M2", "四选一 · 五类题与五类陷阱", "定位 + 同义改写 + 排除", (
        '<div class="sect-h" id="reading-s1">五类题型的标志与做法<span class="pgx">先判题型，再选题法</span></div>' + qt_tbl
        + '<div class="sect-h" id="reading-s2">错误选项的五种套路<span class="pgx">排除比硬选更容易</span></div>' + trap_tbl
        + '<div class="sect-h" id="reading-s3">同义替换速查<span class="pgx">正确选项的常见改写</span></div>' + syn_tbl
    ))
    m3 = mod("M3", "时间分配与练习方法", "阅读 30 分争取 32–35 分钟内做完", time_tbl)

    inner = lead + m1 + m2 + m3
    return '<section class="unit mth" id="reading" data-unit="reading" data-title="阅读">\n' + head + "\n" + qk + "\n" + inner + "\n</section>"


# ====================================================================== 翻译
def translation():
    head = unit_head("05", "翻译", "20 分 · 中翻英 10 + 英翻中 10",
                     "中翻英 10 分：五篇 Text A 课文　·　英翻中 10 分：五篇 Text B 课文　·　教材 Translation 原题 5 篇 + 英译中同主题练习 5 篇", "translation")
    qk = qk_block(
        "translation",
        [
            '<b>中译英：</b>先断句找主干（谁 + 做什么）→ 定时态语态 → 把定语、状语放到位 → 不会的词换一个会说的同义表达 → 检查主谓、单复数、冠词、介词。',
            '<b>英译中：</b>先找主句谓语 → 把定语从句 / 非谓语拆成中文短句 → 被动转主动 → 抽象名词加动词 → 最后逐句润色，删掉翻译腔。',
            '<b>来源决定重点：</b>中翻英来自 Text A，英翻中来自 Text B —— 把五篇 Text A 的重点句型和词汇背熟，翻译就顺手一半。',
        ],
        [
            '<b>逐词硬译：</b>中译英不要按照中文语序逐词对；先定英文主干，再往上挂修饰语。',
            '<b>中译英漏时态 / 单复数 / 冠词：</b>时态看时间状语（了、将、已经）；「人们的」「各种各样的」注意复数与冠词。',
            '<b>英译中不拆长句：</b>英语长句里的定语从句、同位语要拆成中文短句或分句，不然会写出「翻译腔」。',
            '<b>课文原句不熟：</b>翻译题直接取自课文句子，课文里老师划过的长句一定要逐句翻译一遍。',
        ],
        [
            ("中翻英 5 篇（教材原题）", "关键词 + 参考译文 + 逐句点拨"),
            ("英翻中 5 篇（同主题练习）", "断句 + 参考译文 + 技巧"),
            ("翻译技巧", "断句 / 转译 / 主被动 / 语序"),
            ("高频表达", "50 组"),
        ],
        "2–3 天",
    )

    lead = ('<p class="lead">翻译 20 分：<b>中翻英 10 分从五篇 Text A 课文出，英翻中 10 分从五篇 Text B 课文出</b>。'
            '这意味着两件事：第一，五篇课文的主题词汇和典型句式必须熟；第二，复习时要<b>动笔译</b>，不要只用眼睛看。'
            '下面先给中译英、英译中各 5 步做题法，再放 5 篇教材 Translation 原题（带关键词、参考译文和逐句点拨）'
            '和 5 篇同主题英译中练习。</p>')

    # ---- M1 中译英 5 步
    c2e_steps = [
        ("① 断句找主干", "先圈出「谁 + 做了什么 + 什么」，把中文长句拆成 2–3 个英文句子或从句。",
         "教育是发展科学技术、培养人才的基础。→ <i>Education is the foundation for …</i>（主干：教育是基础）"),
        ("② 定时态和语态", "根据「了、将、已经、正在、要」等时间词定；中文无主句常转被动或 there be。",
         "一定要少说空话，多做工作。→ <i>There must be less empty talk and more hard work.</i>"),
        ("③ 装定语和状语", "中文定语在前，英文短的在前、长的后置（of / 介词短语 / 定语从句 / 分词）。",
         "有社会主义觉悟、有文化的劳动者 → <i>a worker with both socialist consciousness and culture</i>"),
        ("④ 转译（换词性、换主语）", "动词转名词、名词转动词、形容词转介词短语；中文的主语不一定是英文的主语。",
         "广泛利用 → <i>make use of … on a wide scale</i>；普及 → <i>make … universal</i>"),
        ("⑤ 检查五件事", "主谓一致、单复数、冠词、时态、介词与固定搭配。",
         "「九年义务教育」<i>nine-year compulsory education</i>（nine-year 作定语不加 s）"),
    ]
    c2e_html = '<table class="en-tbl sent"><colgroup><col style="width:20%"><col style="width:44%"><col style="width:36%"></colgroup><thead><tr><th>步骤</th><th>做什么</th><th>示例</th></tr></thead><tbody>' + "".join(
        '<tr><td class="fn">%s</td><td>%s</td><td>%s</td></tr>' % r for r in c2e_steps
    ) + "</tbody></table>"

    # ---- 5 篇教材翻译原题
    tr_meta = {1: "College Life", 2: "Understanding Relationships", 4: "Leisure",
               5: "Language Learning", 6: "Food and Culture"}
    cards = []
    for n in (1, 2, 4, 5, 6):
        d = TRANS[str(n)]
        zh = "".join("<p>%s</p>" % z for z in d["zh"])
        kw = "".join("<i>%s</i>" % k for k in d["kw"])
        en = "".join("<p>%s</p>" % r for r in d["ref"])
        seg = "".join(
            '<li><span class="seg-zh">' + str(s[0]) + '</span><span class="seg-en">' + str(s[1]) + '</span><span class="seg-note">' + str(s[2]) + '</span></li>'
            for s in d["seg"]
        )
        cards.append(
            '<div class="tr-card" id="tr-u%d">\n'
            '<div class="tr-h"><span class="tr-u">Unit %d</span><b>%s</b><span class="tr-meta">中译英 · 教材原题 · %d 个关键词</span></div>\n'
            '<div class="tr-zh">%s</div>\n'
            '<div class="tr-kw"><span class="tr-kw-t">教材给出的关键词</span>%s</div>\n'
            '<details class="tr-a"><summary>展开参考译文与逐句点拨</summary>\n'
            '<div class="tr-en">%s</div>\n'
            '<ol class="tr-seg">%s</ol>\n'
            '</details>\n'
            '</div>' % (n, n, tr_meta[n], len(d["kw"]), zh, kw, en, seg)
        )
    tr_cards = "".join(cards)

    # ---- 英译中 5 篇同主题练习
    ec = [
        (1, "What University Taught Me（同主题）",
         "Moving to university is rarely as easy as films suggest. For many students, the first real lesson is not academic at all: they have to learn to cook, clean and manage their money on their own. Some even feel ashamed of asking for help when they struggle. Yet the most valuable lesson university teaches is that struggling alone is unnecessary. Once students open up to friends or teachers, they often find the support they need — and discover that they are far stronger than they believed.",
         "搬到大学来很少像电影里演得那么轻松。对许多学生来说，真正的第一课根本不在学业上：他们得学会自己做饭、打扫、管钱。有些人在撑不下去时甚至不好意思开口求助。然而，大学教给人的最宝贵的一课是：不必一个人硬扛。一旦学生向朋友或老师敞开心扉，往往就能找到需要的支持，也会发现自己远比想象中坚强。",
         "① <i>not … at all</i> 译为「根本不……」；② <i>on their own</i> = 独立地、靠自己；③ <i>feel ashamed of doing</i> 不好意思做某事；④ <i>struggling alone is unnecessary</i> 动名词作主语 → 「不必一个人硬扛」；⑤ 破折号后的 <i>discover that …</i> 顺译为并列分句。"),
        (2, "How Writing 365 Thank-You Notes Helped Me Reconnect（同主题）",
         "One winter, the writer decided to send a thank-you note every day for a year. At first it felt like a small experiment. Gradually, however, the habit changed the way he looked at his life. Instead of focusing on what he lacked, he began to notice the people who had quietly helped him. Some notes led to long-overdue conversations; others reconnected him with friends he had not spoken to in years. What began as a simple task became a lesson in gratitude: saying thank you costs little, but it can restore a relationship.",
         "有一年冬天，这位作者决定在一年里每天寄出一张感谢卡。起初，这就像一个小实验。然而渐渐地，这个习惯改变了他看待生活的方式。他不再盯着自己缺少什么，而是开始留意那些默默帮助过他的人。有些卡片带来了拖欠已久的交谈，有些则让他与多年未曾联系的朋友重新取得联系。一件最初看似简单的小事，最后成了关于感恩的一课：说声谢谢花不了什么，却能修复一段关系。",
         "① <i>However</i> 插入语提前译；② <i>Instead of focusing on …</i> 介词短语转动词「不再盯着……而是……」；③ <i>who had quietly helped him</i> 定语从句前置或拆句；④ <i>long-overdue</i> 拆成「拖欠已久的」；⑤ <i>What began as … became …</i> 主语从句 → 「一件最初……的小事，最后成了……」。"),
        (3, "Leisure and Hobbies（同主题）",
         "Many people assume that hobbies are simply a way to kill time. In fact, a serious hobby asks for more than spare time. It takes money, patience and a willingness to start again after failure. A photographer may spend months saving for a lens; an amateur runner may get up before dawn for years. Yet the price is often worth paying. A hobby gives us a sense of progress that daily routines rarely offer, and it teaches us that enjoyment and effort can go hand in hand.",
         "很多人以为爱好不过是消磨时间的办法。事实上，一项认真对待的爱好需要的远不止空闲时间。它需要金钱、耐心，以及失败后重新开始的意愿。摄影爱好者可能攒好几个月的钱买一支镜头；业余跑者可能多年坚持天不亮就起床。然而这份代价往往值得。爱好能带来日常琐事很少给予的进步感，也让我们明白：享受与付出可以并行不悖。",
         "① <i>assume that …</i> 译为「以为」；② <i>asks for more than spare time</i> 拟人动词 → 「需要的远不止空闲时间」；③ <i>it takes …</i> 句型省译主语；④ 分号前后并列，中文保留分号或改逗号；⑤ <i>go hand in hand</i> 译「并行不悖 / 相辅相成」。"),
        (4, "Language Learners（同主题）",
         "You do not need special talent to learn a language, but you do need a reason to keep going. The learners in these stories began with little more than curiosity. Some learned by listening to songs and films; others found pen pals or studied in adult classes after work. Progress was slow at first, and mistakes were frequent. What made the difference was not their memory, but their willingness to use every opportunity to practise. Over time, language stopped being a subject they studied and became a way of seeing the world.",
         "学一门语言不需要特别的天赋，但你需要一个坚持下去的理由。这些故事里的学习者起初有的不过是好奇心。有人靠听歌、看电影学习，有人找到笔友，也有人在下班后去上成人班。起初进步很慢，错误也很频繁。真正起作用的不是记性，而是他们愿意抓住每一个机会去练习。久而久之，语言不再是他们学习的一门科目，而成了他们看世界的一种方式。",
         "① <i>do need</i> 强调 → 「确实需要」；② <i>little more than curiosity</i> 译「不过是好奇心」；③ <i>Some … others …</i> 分号并列；④ <i>What made the difference was not … but …</i> 主语从句 + not…but → 「真正起作用的不是……而是……」；⑤ <i>stopped being … and became …</i> 译为「不再是……而成了……」。"),
        (5, "Holding on to Heritage（同主题）",
         "Every dish carries a story. Yet as fast food spreads and families grow busier, many old recipes are disappearing. Grandparents who once cooked traditional meals for the whole family now live alone, and the young sometimes prefer burgers to dishes that took hours to prepare. This does not mean that tradition must be frozen in the past. Heritage survives when it is shared: when a father teaches his child to make dumplings, or a school invites a local cook to show students how to steam rice cakes. A food culture is kept alive not by museums, but by the hands that cook it.",
         "每道菜都承载着一个故事。然而随着快餐流行、家庭越来越忙，许多老菜谱正在消失。曾经为全家做传统饭菜的祖辈如今独自生活，年轻人有时宁愿吃汉堡，也不愿吃需要花几小时准备的菜肴。这并不意味着传统必须被封存在过去。传统在分享中才能延续：当父亲教孩子包饺子，或学校请来本地厨师教学生蒸年糕。饮食文化不是靠博物馆活着的，而是靠那一双双手把它做出来。",
         "① <i>as</i> 引导时间/原因状语 → 「随着……」；② <i>who once cooked …</i> 定语从句前置；③ <i>prefer A to B</i> 译「宁愿……也不愿……」；④ <i>must be frozen</i> 被动转主动/存现「被封存在」；⑤ 冒号后的举例保留；⑥ <i>not by …, but by …</i> 强调对比。"),
    ]
    ec_cards = []
    for n, title, en, zh, tips in ec:
        ec_cards.append(
            '<div class="tr-card" id="tr-ec-u%d">\n'
            '<div class="tr-h"><span class="tr-u">Unit %d</span><b>%s</b><span class="tr-meta">英翻中 · 同主题练习（非课文原句）</span></div>\n'
            '<div class="tr-en-src">%s</div>\n'
            '<details class="tr-a"><summary>展开参考译文与技巧点</summary>\n'
            '<div class="tr-zh tr-zh-ref">%s</div>\n'
            '<p class="tr-tip"><b>技巧点：</b>%s</p>\n'
            '</details>\n'
            '</div>' % (n, n, title, en, zh, tips)
        )
    ec_html = "".join(ec_cards)

    # ---- 高频表达
    phr_rows = [
        ("教育 / 成长", "be the foundation for；enable sb. to do；make … universal；lay equal stress on；develop morally, intellectually and physically"),
        ("人际 / 情感", "be of great importance；be sensitive toward others' needs；take criticism well；admit one's mistakes；take responsibility；let one's ego get in the way"),
        ("翻译转换", "make use of … on a wide scale；attach equal importance to；there must be less … and more …；the road to … is long；with a history of …"),
        ("休闲 / 兴趣", "take to doing sth.；fall into three stages；cast aside worries；be good for mental and physical health；a way to kill time；go hand in hand"),
        ("语言学习", "be like …；inspire questions about …；thought-provoking；be fascinated by；take up a language；make progress；pick up a language"),
        ("饮食文化", "be indispensable to；originate from；have a tradition of thrift；be regarded as a virtue worth promoting；the more … the more …；be high in oil and sugar"),
        ("社会话题", "be traced back to；with a history of over … years；at the high time for；play a role in；raise public awareness of；strike a balance between A and B"),
    ]
    phr_tbl = '<table class="en-tbl sent"><colgroup><col style="width:18%"><col style="width:82%"></colgroup><thead><tr><th>话题</th><th>高分表达（写作用得上，翻译也用得上）</th></tr></thead><tbody>' + "".join(
        '<tr><td class="fn">%s</td><td class="sen">%s</td></tr>' % r for r in phr_rows
    ) + "</tbody></table>"

    # ---- 英译中 5 步
    e2c_steps = [
        ("① 找主句谓语", "一个英语长句先找主谓宾；从句、非谓语先用括号括起来，骨架就出来了。", "<i>Grandparents who once cooked … now live alone.</i> → 主干：祖辈如今独自生活。"),
        ("② 拆长定语", "定语从句、介词短语、分词修饰语，中文里拆成前置定语（短）或后置分句（长）。", "<i>a worker with both socialist consciousness and culture</i> → 「有社会主义觉悟、有文化的劳动者」"),
        ("③ 被动转主动", "英语被动多，中文主动多；必要时补出泛指主语或改成「得到了 / 受到了」。", "<i>fish is given as a gift</i> → 「鱼也作为礼物送给……」"),
        ("④ 抽象名词转动词", "英语的抽象名词短语，中文常译成动词（make use of → 利用；be of importance → 很重要）。", "<i>the pronunciation of “fish” and “surplus” are identical</i> → 「‘鱼’与‘余’发音相同」"),
        ("⑤ 润色中文", "读一遍中文：删翻译腔（「被」「的」堆叠），调整语序，句子要像中文。", "先直译 → 再按中文语序重写一遍。"),
    ]
    e2c_html = '<table class="en-tbl sent"><colgroup><col style="width:18%"><col style="width:46%"><col style="width:36%"></colgroup><thead><tr><th>步骤</th><th>做什么</th><th>示例</th></tr></thead><tbody>' + "".join(
        '<tr><td class="fn">%s</td><td>%s</td><td>%s</td></tr>' % r for r in e2c_steps
    ) + "</tbody></table>"

    m1 = mod("M1", "中译英 · 五步法与教材原题", "这 5 篇是《领航大学英语》课后 Translation 原题（给关键词、参考译文与逐句点拨）", (
        c2e_html
        + '<div class="mf-note"><b>怎么用这 5 篇：</b>先遮住参考译文，按五步法自己完整译一遍（每篇限时 8–10 分钟），再展开对照。'
          '对照时不要只看「意思差不多」，要逐句看：主干对不对、时态对不对、关键词有没有用上、有没有漏掉单复数。'
          '这 5 篇同时是写作素材：很多表达（make use of, lay equal stress on, be regarded as …）可以直接搬进议论文。</div>'
        + tr_cards
    ))

    m2 = mod("M2", "英译中 · 五步法与同主题练习", "英译中来自 Text B 课文；下面 5 篇按 Text B 主题编写，用于练手（非课文原句）", (
        e2c_html
        + '<div class="mf-note"><b>注意：</b>真正的考题出自五篇 Text B 课文。这里 5 篇是<b>同主题练习段落</b>，不是课文原句，'
          '用来练「断句 + 拆定语 + 转主动」；练完后请务必把教材 Text B 逐段口译一遍（尤其老师上课划过的句子）。</div>'
        + ec_html
    ))

    m3 = mod("M3", "翻译高频表达与常见转换", "写作、翻译两边都能用", (
        '<div class="sect-h" id="translation-s1">常考话题的高分表达<span class="pgx">按五个单元话题整理</span></div>' + phr_tbl
        + '<div class="mf-note ok"><b>考场上实在不会的词：</b>换一个会说的近义表达，不要空着。'
          '例如「象征意义」= symbolic meaning；「不可或缺」= be indispensable to / be a must；「日益富裕」= become increasingly rich；'
          '「发扬美德」= promote a virtue。意思说清、语法正确，就能拿大部分分。</div>'
    ))

    inner = lead + m1 + m2 + m3
    return '<section class="unit mth" id="translation" data-unit="translation" data-title="翻译">\n' + head + "\n" + qk + "\n" + inner + "\n</section>"


# ====================================================================== 冲刺计划
DAYS = [
    ("D-7", "词汇 Unit 1 + Unit 2", "约 2.5 小时", [
        "过 Unit 1 词表：核心词 8 + 短语 4 + 补充 14，遮住右列自测一遍（错词做记号）",
        "过 Unit 2 词表，重点：acquaintance, reliable, generous, gratitude, get along with, count on",
        "词族表背前 10 组（rely / prefer / enthusiasm / confidence / fluent …）",
        "读 2 篇范文（范文 1、2）：圈出立场句、主题句、让步句",
    ]),
    ("D-6", "词汇 Unit 4 / 5 / 6", "约 2.5 小时", [
        "过 Unit 4 词表：leisure, hobby, unwind, take up, spare, be into + Text A 重点词（movies）",
        "过 Unit 5 词表：fluent, vocabulary, memorize, strategy, pick up, come across, make progress",
        "过 Unit 6 词表：cuisine, flavour, ingredient, mild, recipe, be used to, cut down on",
        "做词汇自测 16 题，错题回到词表抄下原句",
    ]),
    ("D-5", "写作 · 骨架与句型", "约 2.5 小时", [
        "背三段结构：开头 3 句 / 主体 3–5 句 / 结尾 2–3 句；牢记字数预算 35–45 / 85–100 / 25–35",
        "每类句型挑 2 句背熟：开头、理由、举例、让步、反驳、结尾",
        "背 20 组升级替换（very important → vital 等）",
        "读范文 3、4；把 4 篇范文的「让步 + 反驳」段落抄一遍",
    ]),
    ("D-4", "写作 · 动笔 + 翻译中译英", "约 3 小时", [
        "从 6 道预测题里选 2 道，各限时 25 分钟写一篇 120–180 词议论文（用写作练习区数字数）",
        "写完用自检清单逐条改：立场句、两个理由、让步、字数、基础语法",
        "中译英：教材原题 Unit 1、Unit 2 先自己译，再对照参考译文，抄下 5 个写错的搭配",
    ]),
    ("D-3", "翻译中译英 + 英译中", "约 3 小时", [
        "中译英：教材原题 Unit 4、Unit 5、Unit 6 各限时 8–10 分钟，对照译文 + 逐句点拨",
        "英译中：同主题练习 5 篇，先划主干再译，对照参考答案看断句差在哪",
        "把教材五篇 Text B 逐段口译一遍（考题出自课文）",
        "背翻译高频表达表里自己不会的 10 条",
    ]),
    ("D-2", "听力 + 阅读 + 套题", "约 3 小时", [
        "做 1 套 U 校园 unit test 或 further listening（限时，按第一遍 + 第二遍流程）",
        "做 2 篇四选一 + 1 篇匹配或完形，限时 35 分钟；每道错题写：定位词 / 同义改写 / 陷阱类型",
        "回看听力、阅读两章的信号词与流程",
        "把两篇作文检查一遍：有没有 learn knowledge、improve my English level 这类中式表达",
    ]),
    ("D-1", "只复习速查 + 调整状态", "约 1.5 小时", [
        "过 5 个单元词表（只看做记号的错词）+ 词族表后半",
        "默写议论文三段骨架 + 10 个句型 + 20 组升级替换",
        "看一遍写作自检清单、翻译五步法、听力/阅读流程图",
        "23:00 前睡；考前一天不刷新题、不熬夜背新词",
    ]),
]


def plan():
    head = unit_head("06", "7 天冲刺计划", "打卡 · 考场策略 · 最后叮嘱",
                     "按 7 天倒着排，每天 2–3 小时；勾选进度存在本机（换设备不同步）", "plan")
    lead = ('<p class="lead">如果还剩一周，按 D-7 → D-1 走；如果只剩一两天，直接看最后的「只剩一天 / 只剩三小时」。'
            '每天的任务都指向本页已有内容（词表、范文、翻译原题、自测、技巧），不需要另找资料。</p>')

    days_html = ['<div class="mf-plan">']
    for tag, title, time, tasks in DAYS:
        labels = "".join(
            '<label><input type="checkbox" data-check="%s-%d"><span>%s</span></label>' % (tag.lower(), i + 1, t)
            for i, t in enumerate(tasks)
        )
        days_html.append('<div class="mf-day"><h4>%s <em>%s</em><span>%s</span></h4>%s</div>' % (tag, title, time, labels))
    days_html.append("</div>")
    days_block = "".join(days_html)

    time_rows = [
        ("写作", "25–30 分钟", "先花 3 分钟列提纲（立场 + 2 理由 + 让步），再写；留 3 分钟查语法。", "写够 155–170 词，三段清楚"),
        ("听力", "按播放节奏", "播题前抢读选项；错过立刻放过，跟上下一题。", "不在一个词上卡住"),
        ("单词和词组填空", "15 分钟", "先判词性再选词；先填会的，缩小词库。", "检查形式（时态 / 单复数 / 比较级）"),
        ("阅读", "30–35 分钟", "匹配 10–12 分钟；四选一每篇 8–9 分钟；先题干后文章。", "定位 → 同义改写 → 排除"),
        ("翻译", "20 分钟", "中译英先找主干再挂修饰；英译中先拆长句再润色。", "主谓一致、单复数、时态、冠词"),
        ("检查", "5 分钟", "答题卡、拼写、词形、字数、作文立场句。", "不轻易改第一直觉的阅读答案"),
    ]
    time_tbl = '<table class="en-tbl struct"><colgroup><col style="width:16%"><col style="width:15%"><col style="width:44%"><col style="width:25%"></colgroup><thead><tr><th>题型</th><th>建议用时</th><th>做法</th><th>检查点</th></tr></thead><tbody>' + "".join(
        '<tr><td><b>%s</b></td><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in time_rows
    ) + "</tbody></table>"

    checks = [
        "作文：立场句在开头段，主体两理由 + 让步反驳，结尾不引入新理由",
        "作文：字数 120–180（目标 155–170），每段至少两句",
        "作文：没有 learn knowledge / improve my level / with the development of society 这类空话",
        "词汇：12 个以上核心词能拼写，短语的介词没写错",
        "词汇：词性、时态、单复数、比较级都检查过",
        "翻译：中译英主干完整，冠词 / 单复数 / 时态无错",
        "翻译：英译中没有明显翻译腔，长句拆开了",
        "阅读：每道题都能在原文指出依据句",
        "听力：播放前读题、错过不纠结",
        "答题卡涂写或填写没有错位",
    ]
    final_chk = "".join(
        '<label class="chk"><input type="checkbox" data-check="final-%d"><span>%s</span></label>' % (i + 1, c)
        for i, c in enumerate(checks)
    )

    last = (
        '<div class="mf-note ok"><b>只剩一天：</b>只做三件事——① 5 个单元词表遮住右列自测错词；② 背 4 篇范文的立场句 + 让步段 + 10 个句型；'
        '③ 把 5 篇中译英原题的参考译文读熟。然后早睡。</div>'
        '<div class="mf-note"><b>只剩三小时：</b>① 速览写作骨架与句型表；② 背范文 1 和范文 2 的「开头 + 让步 + 结尾」；'
        '③ 过一遍写作自检清单、翻译五步法、阅读三种题型流程；④ 默写 10 组升级替换。不要开新题。</div>'
    )

    foot = (
        '<div class="mf-foot">'
        '<p><b>资料依据：</b>老师公布的《大学英语 A1/B1 期末考试题型及分数构成》（照片转写：写作 15 分议论文 120–180 词；听力 15 分，News report / Conversation / Passage；'
        '单词和词组填空 20 分，范围 Unit 1、2、4、5、6 的 Text A 单词和词组，可参照 Use of Language；阅读 30 分，1 篇完形或匹配 10×1 + 2 篇四选一 5×2×2；'
        '翻译 20 分，中翻英 10 分取自五篇 Text A、英翻中 10 分取自五篇 Text B）；《领航大学英语 综合教程 1》相关单元；本站 <a href="./b1.html">b1.html</a> 的单元词汇与教材 Translation 原题。</p>'
        '<p><b>说明：</b>4 篇议论文范文、预测题提纲、英译中 5 篇同主题段落、听力/阅读技巧与词汇自测为本页编写；教材 Translation 原题（中文原文、关键词、参考译文、逐句点拨）来自本站已录入的《领航大学英语·综合教程 1》课后 Translation；'
        '词汇表按「主题核心词 + 课后词库高频词 + 已核实的 Text A 重点词（Unit 1 / 2 / 4）」整理，最终范围以老师划的重点与教材每单元 Text A 后的 Words and Phrases / Use of Language 词库为准。</p>'
        '<p><b>本机数据：</b>词汇自测（cw.enfinal.cloze）、作文草稿（cw.enfinal.draft）、检查清单与打卡（cw.enfinal.checks）只保存在当前浏览器；清空站点数据会一并清除。</p>'
        '<p><b>配套页面：</b><a href="./b1.html">大学英语第 1 册 · 课内习题</a> · <a href="./index.html">课程学习站</a> · <a href="./cet4.html">四级学习专区</a></p>'
        '</div>'
    )

    inner = (
        lead
        + mod("M1", "7 天打卡清单", "勾选即保存；按天推进，不必一次做完", days_block)
        + mod("M2", "考场时间分配与答题顺序", "按 120 分钟卷面给出建议", time_tbl)
        + mod("M3", "交卷前检查清单", "最后 5 分钟逐条过", '<div class="en-checks">' + final_chk + "</div>")
        + mod("M4", "只剩一天 / 只剩三小时", "时间不够时的最小复习集", last)
        + foot
    )
    return '<section class="unit mth" id="plan" data-unit="plan" data-title="冲刺计划">\n' + head + "\n" + inner + "\n</section>"
