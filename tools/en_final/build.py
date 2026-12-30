# -*- coding: utf-8 -*-
"""组装并输出 site/en/en-final.html（大学英语 B1 期末复习）。"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import common
import writing
import vocab
import sections


def main():
    units = [
        sections.overview(),
        writing.build(),
        vocab.build(),
        sections.listening(),
        sections.reading(),
        sections.translation(),
        sections.plan(),
    ]
    body_units = "\n".join(units)

    def count(pat):
        return len(re.findall(pat, body_units))

    n_rows = count(r'<tr data-mf="1">')
    n_ex = count(r'<div class="ex">')
    n_essay = count(r'<div class="eg essay">')
    n_tr = count(r'<div class="tr-card"')
    n_clz = count(r'class="clz-in"')

    # 校对：统计每篇范文的词数
    essay_counts = []
    for m in re.finditer(r'<div class="eg essay">.*?<div class="eg-s">(.*?)</div>', body_units, re.S):
        raw = re.sub(r'<span class="essay-tag">.*?</span>', "", m.group(1))
        txt = re.sub(r"<[^>]+>", " ", raw)
        txt = re.sub(r"\s+", " ", txt).strip()
        essay_counts.append(len(txt.split()))

    head = (
        '<header class="doc-head">\n'
        '  <div class="eyebrow">课程学习站 · 大学英语 B1 · 期末复习</div>\n'
        '  <h1>大学英语 B1 期末复习<span class="hno">5 题型 · 100 分</span></h1>\n'
        '  <p class="lede">按老师公布的《大学英语 A1/B1 期末考试题型及分数构成》整理：<b>写作</b>只考议论文（120–180 词），'
        '<b>听力</b>三部分与 U 校园 unit test / further listening 同难度，<b>单词和词组填空</b>锁定 Unit 1、2、4、5、6 的 Text A，'
        '<b>阅读</b>一篇完形或匹配 + 两篇四选一，<b>翻译</b>中翻英取自五篇 Text A、英翻中取自五篇 Text B。'
        '先看「考试情报」弄清分值，再按 <b>写作 → 词汇 → 翻译 → 听力 → 阅读</b> 的顺序复习——前三块短期最容易提分。</p>\n'
        '  <div class="chips">\n'
        '    <span class="chipk"><b>写作 15</b> 议论文</span>\n'
        '    <span class="chipk"><b>听力 15</b></span>\n'
        '    <span class="chipk"><b>词汇 20</b></span>\n'
        '    <span class="chipk"><b>阅读 30</b></span>\n'
        '    <span class="chipk"><b>翻译 20</b></span>\n'
        '    <span class="chipk lv">Unit 1 · 2 · 4 · 5 · 6</span>\n'
        '    <a class="chipk lv" href="#writing">背作文骨架</a>\n'
        '    <a class="chipk lv" href="#vocab">背词表</a>\n'
        '    <a class="chipk lv" href="#vocab">做词汇自测</a>\n'
        '  </div>\n'
        '</header>'
    )

    html = common.build_page(
        "大学英语 B1 期末复习 · 议论文写作 / 词汇 / 听力 / 阅读 / 翻译 · 7 天冲刺",
        "深圳技术大学大学英语 B1 期末复习：按考试题型整理议论文写作模板、4 篇范文与 6 道预测题、五单元 Use of Language 原题词库 75 词 + 29 词组与 25 题自测、听力阅读技巧、教材翻译原题与 7 天打卡计划。",
        head + "\n" + body_units,
    )
    out = os.path.join(common.EN, "en-final.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("written:", out)
    print("bytes:", len(html.encode("utf-8")))
    print("memo rows:", n_rows, "ex cards:", n_ex, "essays:", n_essay, "tr cards:", n_tr, "cloze inputs:", n_clz)
    print("essay word counts:", essay_counts)
    for i, c in enumerate(essay_counts, 1):
        if not (120 <= c <= 180):
            print("WARNING essay %d word count out of range: %d" % (i, c))


if __name__ == "__main__":
    main()
