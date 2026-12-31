# -*- coding: utf-8 -*-
"""单词和词组填空单元：按教材 Use of Language 原题词库与原句重建。"""
from common import unit_head, qk_block, mod, memo_table
from uol import UOL, CLOZE
import texta


def _mark(text):
    return text.replace("[[", '<span class="uol-a">').replace("]]", "</span>")


def _item_list(items):
    out = []
    for no, sent, note in items:
        nt = '<span class="uol-note">%s</span>' % note if note else ""
        out.append(
            '<li><span class="uol-no">%d</span><p>%s%s</p></li>' % (no, _mark(sent), nt)
        )
    return '<ol class="uol-list">' + "".join(out) + "</ol>"


def _bank(items):
    return '<div class="uol-bank">' + " · ".join("<i>%s</i>" % w for w in items) + "</div>"


def _words_in_order(u):
    return [w[0] for w in u["words"]]


def _phrases_in_order(u):
    return [p[0] for p in u["phrases"]]


def build():
    head = unit_head(
        "02", "单词和词组填空", "20 分 · 五单元 Text A 单词与词组",
        "范围：Unit 1、2、4、5、6 的 Text A　·　词库与题目按每单元课后 Use of Language 原题录入　·　可搜索、可遮住释义自测",
        "vocab",
    )

    total_words = sum(len(u["words"]) for u in UOL)
    total_phr = sum(len(u["phrases"]) for u in UOL)
    total_items = sum(len(u["word_items"]) + len(u["phrase_items"]) for u in UOL)

    qk = qk_block(
        "vocab",
        [
            "<b>词库口径：</b>直接背每单元 <b>Use of Language</b> 的 15 个单词 + 6–7 个词组，五个单元共 <b>%d 词 + %d 词组</b>；考试从这些词里选词设空。" % (total_words, total_phr),
            "<b>单词题：</b>词库给原形，横线处往往要变形（时态、语态、单复数、副词、名词）；先判词性，再定形式。",
            "<b>词组题：</b>先定词组，再按语境变形（时态、三单、one's / their）；介词是词组的一部分，不能改。",
        ],
        [
            "<b>只背主题词，没背 Use of Language 词库：</b>考场上才发现选项里一半词不认识——这章词表必须逐单元过。",
            "<b>词性判断错：</b>significance（n.）/ informative（adj.）/ occasionally（adv.）/ belie（v.）这类派生词没记词性。",
            "<b>词组忘了变形：</b>come to mind → coming to mind；take one's mind off → takes their mind off；embrace → embraced。",
        ],
        [
            ("原题词库 %d 条" % (total_words + total_phr), "75 词 + 29 词组，可搜索 / 遮住释义自测"),
            ("原题填空 %d 句" % total_items, "教材课件原句 + 答案，按单元折叠"),
            ("打字自测 25 题", "每单元 3 词 + 2 词组，自动判分"),
        ],
        "2–3 天",
    )

    lead = (
        '<p class="lead">词汇题 20 分，范围是五个单元的 <b>Text A 单词和词组</b>，老师也提示参照课后 <b>Use of Language</b> 复习。'
        '这一章不再用「主题词」凑表：<b>词库（15 词 + 6–7 词组）和原题句子全部按外教社课件里的 Use of Language 板块录入</b>，'
        '每单元先是词库（可搜索、可遮住释义自测），再是原题填空（答案已用横线标出，可一键遮住），最后是 25 题打字自测。'
        '背词时请连着句子一起背：考试考的是词形变化后的样子，不是原形。</p>'
        '<div class="mf-note"><b>口径说明：</b>五个单元词库均为原题词库，共 75 词 + 29 词组。原题句子共 %d 句：Unit 5 第 4–7 题原课件未能完整取得，'
        '按 Text A 原句与语境补写并在题后标注「据 Text A 改写」，其余均为课件原句；答案形式（如 embraced / coming to mind）按课件标注。</div>' % total_items
    )

    lead += (
        '<p class="lead">另外，教材每篇 <b>Text A</b> 后都附有 <b>New Words and Expressions</b> 生词表'
        '（也就是课文边上标注的侧栏生词，课上补充讲解的生僻词多半出自这里），五单元共 <b>%d</b> 条，'
        '已按字母序整理成 <b>M5</b>，可搜索、可遮住释义自测。</p>'
        % sum(len(texta.TEXT_A[n]) for n in (1, 2, 4, 5, 6))
    )

    # ---- M1 原题词库
    groups = []
    for u in UOL:
        n = u["n"]
        wrows = []
        for w, pos, zh, ans, no in u["words"]:
            if ans:
                src = '<span class="en-ex">原题 %d：%s</span>' % (no, ans)
            else:
                src = '<span class="en-ex">词库词 · 本套原题未设空</span>'
            wrows.append(
                ('<b>%s</b> <span class="pos">%s</span>' % (w, pos), zh + src)
            )
        prows = []
        for p, zh, ans, no in u["phrases"]:
            prows.append(
                ('<b>%s</b>' % p, zh + '<span class="en-ex">原题 %d：%s</span>' % (no, ans))
            )
        inner = (
            '<h5 class="voc-head">Use of Language 1 · 单词 %d</h5>' % len(u["words"])
            + memo_table(wrows, "26%", "74%")
            + '<h5 class="voc-head">Use of Language 2 · 词组 %d</h5>' % len(u["phrases"])
            + memo_table(prows, "26%", "74%")
        )
        groups.append(
            ("vocab-u%d" % n, "Unit %d · %s　%s" % (n, u["en"], u["text"]), "15 词 + %d 词组" % len(u["phrases"]), inner)
        )

    memo_html = ""
    for gid, title, note, inner in groups:
        memo_html += '<div class="fxgrp" id="%s"><h4>%s<em>%s</em></h4>%s</div>\n' % (gid, title, note, inner)

    m1 = mod("M1", "原题词库 · 5 个单元", "75 个单词 + 29 个词组，全部来自 Use of Language 原题词库", (
        '<div class="mf-tools">'
        '<input id="mfMemoQ" type="search" placeholder="搜词：embrace、come by、insane、 Come to mind…" autocomplete="off" aria-label="搜索词汇">'
        '<span class="cnt" id="mfMemoMeta">共 0 条</span>'
        '<button class="qz-btn" id="mfMemoClear" type="button" hidden>清空</button>'
        '<button class="qz-btn" id="mfVeilBtn" type="button" aria-pressed="false">遮住右列自测</button>'
        "</div>"
        '<p class="mf-memo-tip">「遮住右列自测」会把右列释义与原题信息模糊掉，鼠标移到某一行才显示：先心里默写词义和常考形式，再核对。'
        "右列「原题 5：actual」表示该词在第 5 题以 actual 的形式出现；没有「原题」标注的是词库中本套题未设空的词，也要认识。</p>"
        '<div id="memoWrap">' + memo_html + "</div>"
        '<div class="mf-empty" id="mfMemoEmpty" hidden>没有匹配的词条，换个关键词（英文或中文）试试。</div>'
    ))

    # ---- M2 原题填空
    units_html = []
    for u in UOL:
        n = u["n"]
        wbank = _bank(_words_in_order(u))
        pbank = _bank(_phrases_in_order(u))
        phrase_head = "2. 词组填空" if u["n"] != 5 else "2. 词组改写"
        body = (
            '<h5 class="voc-head">1. 选词填空 · %d 词选 %d（Change forms where necessary）</h5>' % (len(u["words"]), len(u["word_items"]))
            + wbank
            + _item_list(u["word_items"])
            + '<h5 class="voc-head">%s · %d 题</h5>' % (phrase_head, len(u["phrase_items"]))
            + pbank
            + _item_list(u["phrase_items"])
            + ('<p class="mf-memo-tip">%s</p>' % u["note"] if u["note"] else "")
        )
        units_html.append(
            '<details class="uol-unit" id="vocab-u%d-src"><summary><b>Unit %d · %s</b><span>%s</span><em>%d 句</em></summary>%s</details>'
            % (n, n, u["en"], u["text"], len(u["word_items"]) + len(u["phrase_items"]), body)
        )

    m2 = mod("M2", "原题填空 · %d 句" % total_items, "教材课件原句；默认显示答案，可一键遮住", (
        '<div class="uol" id="uolWrap">'
        '<div class="uol-bar"><span>答案已标在横线上；点「遮住答案」后自己先填，点横线处可逐条核对。</span>'
        '<button class="qz-btn" type="button" id="uolVeilBtn" aria-pressed="false">遮住答案</button></div>'
        + "".join(units_html)
        + "</div>"
    ))

    # ---- M3 做题步骤与词形变化
    cards = (
        '<div class="en-grid3">'
        '<div class="mf-card"><h5>① 先定词性</h5><ul>'
        "<li>冠词 / 形容词 / 物主代词后 → 名词：<i>the significance of… / a(n) informative account</i></li>"
        "<li>be / seem / feel / 系动词后或修饰名词 → 形容词：<i>be vulnerable to / become more adept at</i></li>"
        "<li>修饰动词 / 形容词 / 整句 → 副词：<i>incredibly difficult / nominally the leader</i></li>"
        "<li>have / has / had / be + 过去分词 → 完成时或被动：<i>have embraced / has been put on hold</i></li>"
        "</ul></div>"
        '<div class="mf-card"><h5>② 再看搭配</h5><ul>'
        "<li>动词 + 介词：<i>relate to, come by, come down with, cope with, bond with</i></li>"
        "<li>形容词 + 介词：<i>be vulnerable to, be adept at, be emotional about</i></li>"
        "<li>动词 + 宾语：<i>address the concerns, define a clear division, chart a rise</i></li>"
        "<li>固定句型：<i>It is not uncommon that… / be hard to come by / take one's mind off</i></li>"
        "</ul></div>"
        '<div class="mf-card"><h5>③ 最后查形式</h5><ul>'
        "<li>时态：过去式 / 过去分词 / 现在分词（<i>embraced, multiplied, belied, servicing</i>）</li>"
        "<li>单复数：<i>exhibits, crafts</i>；不可数名词不加 s（<i>credit, fluency, erosion</i>）</li>"
        "<li>副词：<i>incredibly, previously, nominally, occasionally</i></li>"
        "<li>拼写：双写辅音（<i>strolled</i>）、去 e（<i>servicing</i>）、y 变 i（<i>multiplied</i>）</li>"
        "</ul></div>"
        "</div>"
    )

    form_rows = [
        ("embrace → embraced", "have + 过去分词：have embraced the concept"),
        ("convince → convince", "to 后接原形：try to convince him"),
        ("multiply → multiplied", "be + 过去分词：were multiplied by the promotion"),
        ("serve → served", "过去式：served him well in his chosen profession"),
        ("mist → misted", "过去式：His eyes misted."),
        ("tighten → tightened", "had + 过去分词：her throat had tightened"),
        ("exhibit → exhibits", "复数名词：The exhibits displayed in the museum"),
        ("aspire → aspired", "had + 过去分词：what I had aspired to be"),
        ("chart → charted", "has + 过去分词：has charted a dramatic rise"),
        ("belie → belied", "过去式：occasionally belied the truth"),
        ("service → servicing", "continue doing：continued servicing customers"),
        ("come to mind → coming to mind", "keep doing：kept coming to mind"),
        ("take one's mind off → takes their mind off", "主语 it，三单 + their 对应 people"),
        ("come by → come by", "to 后接原形：hard to come by"),
        ("put on hold → put on hold", "被动：has been put on hold（put 不变）"),
    ]
    form_tbl = (
        '<table class="en-tbl form"><colgroup><col style="width:38%"><col style="width:62%"></colgroup>'
        "<thead><tr><th>词库原形 → 原题形式</th><th>为什么这样变</th></tr></thead><tbody>"
        + "".join('<tr><td class="fn">%s</td><td>%s</td></tr>' % r for r in form_rows)
        + "</tbody></table>"
    )

    suffix_rows = [
        ("名词后缀", "-tion / -sion：transition, condition, obsession, succession, transformation ｜ -ance / -ence：significance, fluency ｜ -ment：complaint ｜ -ity：fluency（-cy）"),
        ("形容词后缀", "-ive：informative, offensive, excessive ｜ -ous：controversial（-ial）, vulnerable（-able）｜ -ing：exhausting ｜ -ed：embarrassed, adept（形）"),
        ("副词后缀", "-ly：incredibly, previously, nominally, occasionally"),
        ("动词前缀 / 后缀", "over-：overtake ｜ trans-：transfer, transition ｜ -ize：memorize ｜ -ify：modify ｜ -en：tighten"),
    ]
    suffix_tbl = (
        '<table class="en-tbl form"><colgroup><col style="width:22%"><col style="width:78%"></colgroup>'
        "<thead><tr><th>方向</th><th>本册词库里的例词</th></tr></thead><tbody>"
        + "".join('<tr><td class="fn">%s</td><td>%s</td></tr>' % r for r in suffix_rows)
        + "</tbody></table>"
    )

    m3 = mod("M3", "做题步骤与词形变化", "词性 → 搭配 → 形式，三步走；下面只列本套词库里真正考到的变形", (
        cards
        + '<div class="sect-h" id="vocab-s1">原题里出现过的变形<span class="pgx">按原题答案对照</span></div>'
        + form_tbl
        + '<div class="sect-h" id="vocab-s2">词缀速查<span class="pgx">看到生词先拆词性</span></div>'
        + suffix_tbl
    ))

    # ---- M4 打字自测
    items = []
    last_unit = None
    for i, (unit, sent, ans, expl, hint) in enumerate(CLOZE, 1):
        if unit != last_unit:
            uname = next(u["en"] for u in UOL if "U%d" % u["n"] == unit)
            items.append('<h5 class="voc-head">%s · %s</h5>' % (unit, uname))
            last_unit = unit
        q = sent.replace(
            "______",
            '<input class="clz-in" type="text" autocomplete="off" spellcheck="false" data-ans="%s" aria-label="第 %d 空">' % (ans, i),
        )
        items.append(
            '<div class="clz-item"><span class="clz-n">%d</span><div class="clz-body"><p class="clz-q">%s <span class="clz-hint">（%s）</span></p><p class="clz-exp" hidden>%s</p></div></div>'
            % (i, q, hint, expl)
        )

    m4 = mod("M4", "打字自测 · 25 题", "每单元 3 个单词 + 2 个词组，全部取自上面的原题；写完整答案后点检查", (
        '<div class="clz" id="clzBox">'
        + "".join(items)
        + "</div>"
        '<div class="clz-bar">'
        '<button class="qz-btn qz-on" type="button" id="clzCheck">检查答案</button>'
        '<button class="qz-btn" type="button" id="clzShow">显示答案</button>'
        '<button class="qz-btn" type="button" id="clzReset">重做</button>'
        '<span class="clz-score" id="clzScore">还没检查</span>'
        "</div>"
        '<div class="mf-note"><b>检查规则：</b>忽略大小写、首尾空格与标点；词组要写完整（如 on his own / takes their mind off）。'
        "做错的题把解析读一遍，再回到 M1 词库找到该词所在行。括号里是词库原形或提示词。</div>"
    ))

    # ---- M5 课文生词 · Text A 生词表（教材 New Words and Expressions）
    ta_total = sum(len(texta.TEXT_A[n]) for n in (1, 2, 4, 5, 6))
    ta_groups = []
    for n in (1, 2, 4, 5, 6):
        rows = texta.TEXT_A[n]
        u = next(x for x in UOL if x["n"] == n)
        trs = []
        for w, pos, zh in rows:
            pos_html = '<span class="pos">%s</span> ' % pos if pos else ""
            trs.append(
                '<tr data-ta="1"><td class="k"><b>%s</b> %s</td><td class="v">%s</td></tr>'
                % (w, pos_html, zh)
            )
        tbl = (
            '<table class="memo ta-tbl"><colgroup><col style="width:33%"><col style="width:67%"></colgroup>'
            '<thead><tr><th>单词 / 词组</th><th>词性 · 释义</th></tr></thead><tbody>'
            + "".join(trs)
            + "</tbody></table>"
        )
        ta_groups.append(
            '<div class="fxgrp" id="ta-u%d"><h4>Unit %d · %s　%s<em>%d 条</em></h4>%s</div>'
            % (n, n, u["en"], u["text"], len(rows), tbl)
        )
    m5 = mod(
        "M5",
        "课文生词 · Text A 生词表",
        "五单元共 %d 条：教材每篇 Text A 后的 New Words and Expressions 原表（课文侧栏生词），按字母序" % ta_total,
        (
            '<div class="mf-tools">'
            '<input id="mfTaQ" type="search" placeholder="搜生词：crippling、soul-searching、subpar…" autocomplete="off" aria-label="搜索课文生词">'
            '<span class="cnt" id="mfTaMeta">共 %d 条</span>'
            '<button class="qz-btn" id="mfTaClear" type="button" hidden>清空</button>'
            '<button class="qz-btn" id="mfTaVeilBtn" type="button" aria-pressed="false">遮住释义自测</button>'
            "</div>" % ta_total
            + '<p class="mf-memo-tip">这一块是教材 Text A 后的 <b>New Words and Expressions</b> 原表（也就是课文边上标注的那些生词与短语），'
            "课堂上补充讲解的「生僻词」基本都在这里；颜色加粗的是重点操练词汇。用法和 M1 一样：先遮住右列默写中文，再看释义。</p>"
            + '<div id="taWrap">' + "".join(ta_groups) + "</div>"
            + '<div class="mf-empty" id="mfTaEmpty" hidden>没有匹配的词条，换个关键词（英文或中文）试试。</div>'
        ),
    )

    inner = lead + m1 + m2 + m3 + m4 + m5
    return '<section class="unit mth" id="vocab" data-unit="vocab" data-title="单词和词组填空">\n' + head + "\n" + qk + "\n" + inner + "\n</section>"
