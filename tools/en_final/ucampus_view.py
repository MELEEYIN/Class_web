# -*- coding: utf-8 -*-
"""听力单元的 M4 / M5：U校园 Further listening 原题 + Unit test 答案。"""
import html as _html
from common import mod
from ucampus import UCAMPUS, UNIT_TEST

LABEL_ORDER = ["news1", "news2", "conv", "passage"]


def _esc(s):
    return _html.escape(s, quote=False)


def _part(p):
    qs = []
    for i, q in enumerate(p["questions"], 1):
        opts = "".join(
            '<li><b>%s</b> %s</li>' % (k, _esc(o)) for k, o in zip("ABCD", q["opts"])
        )
        qs.append(
            '<li class="uc-q"><p class="uc-stem"><span class="uc-no">%d</span>%s</p>'
            '<ul class="uc-opts">%s</ul><span class="uc-a">答案 %s</span></li>'
            % (i, _esc(q["q"]), opts, q["a"])
        )
    return (
        '<div class="uc-part">'
        '<h5 class="voc-head">%s · %d 题</h5>'
        '<ol class="uc-list">%s</ol>'
        '<details class="uc-sc"><summary>听力原文 · Script</summary><p>%s</p></details>'
        "</div>"
        % (p["label"], len(p["questions"]), "".join(qs), _esc(p["script"]))
    )


def _unit(u):
    total = sum(len(p["questions"]) for p in u["parts"])
    body = "".join(_part(p) for p in u["parts"])
    return (
        '<details class="uc-unit" id="uc-u%d">'
        '<summary><b>Unit %d · %s</b><span>Further listening</span><em>%d 题</em></summary>'
        "<div class=\"uc-body\">%s</div></details>" % (u["n"], u["n"], u["en"], total, body)
    )


def build():
    total_q = sum(len(p["questions"]) for u in UCAMPUS for p in u["parts"])
    m4 = mod(
        "M4",
        "U校园 Further listening 原题 · Units 1–6",
        "%d 题 · 原题 + 答案 + 听力原文；先在 U校园 听一遍做题，再回来对答案" % total_q,
        (
            '<div class="uol uc-wrap" id="ucWrap">'
            '<div class="uol-bar"><span>题目、选项、答案、原文按外教社教师资源包（第四版思政智慧版）逐页录入；'
            '音频在 U校园 课程里。点「显示答案」对答案，点每段末尾的「听力原文」查答案句。</span>'
            '<button class="qz-btn" type="button" id="ucAnsBtn" aria-pressed="false">显示答案</button></div>'
            + "".join(_unit(u) for u in UCAMPUS)
            + "</div>"
            '<p class="mf-memo-tip">用法：① 在 U校园 找到对应 Unit 的 Further listening，按考试节奏听一遍并做 10 秒选择；'
            '② 回本页点「显示答案」对答案；③ 打开「听力原文」，用笔圈出每题答案句与同义改写，再听第二遍。</p>'
        ),
    )

    rows = []
    for n in range(1, 7):
        raw = "".join(UNIT_TEST.get(n, "").split()).upper()
        parts = [raw[:3], raw[3:7], raw[7:10]]
        cells = "".join(
            '<td><span class="uc-key">%s</span></td>' % " ".join(p)
            for p in parts
        )
        en = next((u["en"] for u in UCAMPUS if u["n"] == n), "")
        rows.append('<tr><td class="fn">Unit %d · %s</td>%s</tr>' % (n, en, cells))
    tst_tbl = (
        '<table class="en-tbl form uc-keytbl"><colgroup><col style="width:34%"><col style="width:22%"><col style="width:22%"><col style="width:22%"></colgroup>'
        "<thead><tr><th>单元</th><th>News report（3）</th><th>Conversation（4）</th><th>Passage（3）</th></tr></thead><tbody>"
        + "".join(rows)
        + "</tbody></table>"
    )

    m5 = mod(
        "M5",
        "U校园 Unit test · 答案对照",
        "Unit test 是 U校园 线上另一套 10 题（News report 3 + Conversation 4 + Passage 3）；题干与音频在平台内，这里放答案方便你做完核对",
        (
            '<p class="lead">U校园 每个单元还有一个 <b>Unit test</b>，题型和期末听力一致：'
            '<b>3 题 News report + 4 题 Conversation + 3 题 Passage</b>，共 10 题。题目和音频只在 U校园 课程里，'
            '本页不复制；下面是公开流传的答案字母，做完平台测试后对照用（若与平台显示不一致，以平台为准）。</p>'
            + tst_tbl
            + '<div class="mf-note"><b>建议顺序：</b>先在 U校园 把 Unit test 限时做完 → 对照上表 → 错题回到 M4 的 Further listening 原文里'
            '找答案句和同义改写；Unit test 错得多的单元，再把该单元 Further listening 做第二遍。</div>'
        ),
    )

    return m4 + m5
