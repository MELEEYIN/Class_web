# -*- coding: utf-8 -*-
"""
build_cet_answers.py — 仅从「带文字层的解析册」抽取答案速查（当前 = 2026-06 三套，四/六级）。

背景：其余年份的解析册都是扫描图片，OCR 双栏错位，抽出的答案不可靠，故不录入（页面给解析册指针）。
2026-06 解析册是文字层 PDF，可直接读到 “26 . 答案为N) squeezed” 这类句子，按题号取答案字母。

输出：tools/data/cet4_answers.json / cet6_answers.json
      { "<paper_id>": { "listening": {"1":"A",...}, "reading": {"26":"N",...} } }

用法：python tools/build_cet_answers.py
"""
import io
import json
import os
import re
import sys

import pymupdf

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

# 2026-06 解析册（文字层）
SOURCES = {
    "cet4": (r"E:\网课\四六级\四级\真题\2026年6月CET4题+答案+听力",
             "2026年6月英语四级解析第%d套.pdf"),
    "cet6": (r"E:\网课\四六级\六级\真题\2026年6月CET6题+答案+听力",
             "2026年6月英语六级解析第%d套.pdf"),
}

# 各题段答案字母的合法范围
RANGE = {}
for n in range(1, 26):      # 听力 1-25
    RANGE[n] = set("ABCD")
for n in range(26, 46):     # 选词 26-35 / 段落匹配 36-45：A-O
    RANGE[n] = set("ABCDEFGHIJKLMNO")
for n in range(46, 56):     # 仔细阅读 46-55：A-D
    RANGE[n] = set("ABCD")


def _norm_letter(x):
    """解析册文字层里 I/O 常被渲染成 1/0/l/o，这里归一。"""
    return {"0": "O", "1": "I", "l": "I", "i": "I", "o": "O"}.get(x, x).upper()


def extract_answers(text):
    """只认「题号 + 紧邻的『答案为X』」这种局部、可靠的写法，避免双栏错位。
    形如：26. 答案为1 ) physical  /  32 答案为0) trigger  /  29. 答案为N) sig..."""
    t = text.replace("\u3000", " ")
    out = {}
    for m in re.finditer(r"(?<!\d)(\d{1,2})\s*[\.．、]?\s*答案为\s*[（(]?\s*([0-9A-Oa-o])(?![A-Za-z0-9])", t):
        no = int(m.group(1))
        letter = _norm_letter(m.group(2))
        if no in RANGE and letter in RANGE[no] and no not in out:
            out[no] = letter
    return out


def split_listen_read(ans):
    listen = {str(k): v for k, v in sorted(ans.items()) if 1 <= k <= 25}
    read = {str(k): v for k, v in sorted(ans.items()) if 26 <= k <= 55}
    return listen, read


def build(level, name):
    folder, pat = SOURCES[level]
    papers = {}
    for n in (1, 2, 3):
        fp = os.path.join(folder, pat % n)
        if not os.path.exists(fp):
            print("  缺少", fp)
            continue
        text = "\n".join(pg.get_text() for pg in pymupdf.open(fp))
        ans = extract_answers(text)
        listen, read = split_listen_read(ans)
        pid = "2026-06-%d" % n
        papers[pid] = {"listening": listen, "reading": read}
        print("  %s 听力 %2d 题 / 阅读 %2d 题  (cloze:%s)" % (
            pid, len(listen), len(read),
            "".join(read.get(str(q), "·") for q in range(26, 36))))
    out = os.path.join(DATA, name)
    json.dump({"papers": papers}, io.open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("wrote", out, "papers:", len(papers))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    print("== CET4 ==")
    build("cet4", "cet4_answers.json")
    print("== CET6 ==")
    build("cet6", "cet6_answers.json")
