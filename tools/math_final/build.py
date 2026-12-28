# -*- coding: utf-8 -*-
"""组装并输出 repo/site/en/math-final.html。"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import common
import u_overview
import u_ch1
import u_ch2
import u_ch3
import u_ch4
import u_ch5
import u_formulas
import u_drill
import u_plan


def main():
    units = [
        u_overview.build(),
        u_ch1.build(),
        u_ch2.build(),
        u_ch3.build(),
        u_ch4.build(),
        u_ch5.build(),
        u_formulas.build(),
        u_drill.build(),
        u_plan.build(),
    ]
    body_units = "\n".join(units)

    n_eg = len(re.findall(r'class="eg"', body_units))
    n_ex = len(re.findall(r'class="ex"', body_units))
    n_qz = len(re.findall(r'class="qz"', body_units))
    n_kpt = len(re.findall(r'<li id="ch\d-s\d+-p\d+"', body_units))

    head = (
        '<header class="doc-head">\n'
        '  <div class="eyebrow">课程学习站 · 高等数学 B1 · 期末复习</div>\n'
        '  <h1>高数 B1 期末复习<span class="hno">5 章 · 24 节</span></h1>\n'
        '  <p class="lede">按 2026 级《高等数学 B1》教学大纲（IB00046）、同济第八版课件（第 1–5 章）、'
        '2026 期中真题与第一章小测整理。先看「考试情报」弄清考什么、不考什么，再按章过考点与例题；'
        '公式能遮住自测，真题能点选项判分，进度只存在这台设备。期末占总评 <b>60%%</b>，其中第 4、5 章是期中之后新增、只在期末考的部分。</p>\n'
        '  <div class="chips">\n'
        '    <span class="chipk"><b>5</b> 章 · <b>24</b> 节</span>\n'
        '    <span class="chipk"><b>%d</b> 条考点</span>\n'
        '    <span class="chipk"><b>%d</b> 道例题</span>\n'
        '    <span class="chipk"><b>%d</b> 道自测</span>\n'
        '    <span class="chipk"><b>%d</b> 道真题 / 小测</span>\n'
        '    <span class="chipk lv">期末占总评 60%%</span>\n'
        '    <a class="chipk lv" href="#drill">去做真题</a>\n'
        '    <a class="chipk lv" href="#formulas">背公式</a>\n'
        '  </div>\n'
        '</header>' % (n_kpt, n_eg, n_ex, n_qz)
    )

    body = head + "\n" + body_units
    html = common.build_page(
        "高数 B1 期末复习 · 考试情报 / 五章考点 / 必背速查 / 真题演练 / 7 天冲刺",
        "深圳技术大学高等数学 B1 期末复习站：按教学大纲与同济第八版课件整理 5 章 24 节考点、典型例题与易错点，"
        "配必背公式速查（可遮住自测）、2026 期中真题与第一章小测（可判分）、7 天冲刺打卡计划。",
        body,
        '<script src="./math-final.js"></script>',
    )

    out = os.path.join(common.EN, "math-final.html")
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(html)
    print("written:", out)
    print("bytes:", len(html.encode("utf-8")))
    print("kpt:", n_kpt, "eg:", n_eg, "ex:", n_ex, "qz:", n_qz)


if __name__ == "__main__":
    main()
