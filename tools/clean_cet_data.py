# -*- coding: utf-8 -*-
"""
clean_cet_data.py — 修正四/六级原题 JSON 里由 PDF 文本提取带出的两类小瑕疵：
  1) 听力选项末尾误吞入下一节的「Section B / Directions…」说明文字（分节边界串行）；
  2) groups.desc 末尾粘连的 `,\\n3.` 之类题号/换行残留。

只做「去噪」，不改变题目内容、不改结构。可反复运行（幂等）。
先备份为 *.bak（仅本机，不参与部署；如需可加进 .gitignore）。

用法：python tools/clean_cet_data.py
"""
import io
import json
import os
import re
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

FILES = ["cet4_full.json", "cet6_full.json", "cet4_papers.json"]

# 选项里一旦出现下面这些标记，说明已经越界到下一节的说明段，从标记处截断
BLEED = re.compile(
    r"\s+(?:Section\s*[A-C]\b|Directions?\s*[:：]|After\s+you\s+hear|In\s+this\s+section|"
    r"You\s+are\s+required|You\s+must\s+choose|Questions?\s+\d+)",
    re.I,
)
WATERMARK = re.compile(r"(谈辰教育|谈辰图书企业店|淘宝|天猫|旗舰店|易提分|百度云|拼多多|京东)")
GLUED = {
    "passageyou": "passage you",
    "conversationyou": "conversation you",
    "recordingyou": "recording you",
    "reportyou": "report you",
}


def clean_option(v):
    if not isinstance(v, str) or not v:
        return v
    v = re.sub(r"\s+", " ", v).strip()
    v = BLEED.split(v, maxsplit=1)[0]
    v = WATERMARK.sub("", v)
    v = re.sub(r"\s+\d{1,3}\s*$", "", v)          # 尾部页码
    v = re.sub(r"\s{2,}", " ", v).strip()
    return v


def clean_group_desc(d):
    if not isinstance(d, str) or not d:
        return d
    d = re.sub(r"[\s,，]*\n?\s*\d+\.?\s*$", "", d)  # 尾部 “,\n3.” / “\n22.”
    d = re.sub(r"\s+", " ", d).strip().strip(",，")
    for k, rep in GLUED.items():
        d = d.replace(k, rep)
    if d and not d.endswith("."):
        d += "."
    return d


def clean_paper(p):
    n_opt = 0
    for q in p.get("listening", []) or []:
        opts = q.get("opts", {}) or {}
        for L in list(opts.keys()):
            nv = clean_option(opts[L])
            if nv != opts[L]:
                n_opt += 1
            opts[L] = nv
    n_grp = 0
    for g in p.get("groups", []) or []:
        nv = clean_group_desc(g.get("desc", ""))
        if nv != g.get("desc"):
            n_grp += 1
        g["desc"] = nv
    return n_opt, n_grp


def backup(path):
    if os.path.exists(path) and not os.path.exists(path + ".bak"):
        shutil.copyfile(path, path + ".bak")


def process_full(fn):
    path = os.path.join(DATA, fn)
    if not os.path.exists(path):
        print("skip (missing):", fn)
        return
    backup(path)
    d = json.load(io.open(path, encoding="utf-8"))
    tot_opt = tot_grp = 0
    for p in d.get("papers", []):
        a, b = clean_paper(p)
        tot_opt += a
        tot_grp += b
    json.dump(d, io.open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("%-20s 选项修正 %d 处，分组修正 %d 处" % (fn, tot_opt, tot_grp))


def process_papers(fn):
    """cet4_papers.json 结构：sessions[].sets[]（无听力选项，但统一过一遍 group/文本无妨）。"""
    path = os.path.join(DATA, fn)
    if not os.path.exists(path):
        print("skip (missing):", fn)
        return
    backup(path)
    d = json.load(io.open(path, encoding="utf-8"))
    n = 0
    for sess in d.get("sessions", []):
        for st in sess.get("sets", []):
            for k in ("writing", "translation"):
                v = st.get(k, "")
                if isinstance(v, str) and v:
                    nv = re.sub(r"\s{2,}", " ", v).strip()
                    if nv != v:
                        st[k] = nv
                        n += 1
    json.dump(d, io.open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("%-20s 文本规整 %d 处" % (fn, n))


def verify():
    bad = 0
    for fn in ("cet4_full.json", "cet6_full.json"):
        d = json.load(io.open(os.path.join(DATA, fn), encoding="utf-8"))
        for p in d.get("papers", []):
            for q in p.get("listening", []) or []:
                for L, v in (q.get("opts", {}) or {}).items():
                    if re.search(r"Section\s*[A-C]\b|Directions", v or ""):
                        bad += 1
                        print("  [残留] %s Q%s%s: %r" % (p["id"], q.get("no"), L, v[-60:]))
            for g in p.get("groups", []) or []:
                if re.search(r"\d", g.get("desc", "") or ""):
                    bad += 1
                    print("  [残留] %s group: %r" % (p["id"], g.get("desc")))
    print("校验：残留问题 =", bad)
    return bad


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for f in FILES:
        if f.endswith("_full.json"):
            process_full(f)
        else:
            process_papers(f)
    verify()
