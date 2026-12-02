#!/usr/bin/env python3
"""SCI / IEEE 小论文 BibTeX 文献离线体检与引用描述核验表生成脚本（Uni v1.0）。

仅依赖 Python 3.9+ 标准库，不联网。
1. 离线检查 .bib：重复 key、重复标题、缺页码/出处/年份、页码颠倒、仅挂 arXiv 预印本，以及正文引用与 .bib 定义双向比对。
2. 生成带 DOI / Crossref / DBLP 落地链接的元数据核对表与带引用句子原文诚实度核验表。

用法：
  python3 scripts/bib_audit.py refs.bib
  python3 scripts/bib_audit.py refs.bib --tex paper.tex supp.tex --table bib_check.md --claims cite_check.md
"""
from __future__ import annotations

import argparse
import re
import sys
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path
from urllib.parse import quote_plus

CITE_RE = re.compile(r"\\(?:no)?(?:up)?cite[a-zA-Z]*\*?\s*(?:\[[^\]]*\]\s*)*\{([^}]*)\}")


def parse_bib(text: str) -> list[dict]:
    entries = []
    i = 0
    pat = re.compile(r"@\s*([A-Za-z]+)\s*([{(])", re.S)
    while True:
        m = pat.search(text, i)
        if not m:
            break
        etype = m.group(1).lower()
        open_ch = m.group(2)
        close_ch = "}" if open_ch == "{" else ")"
        depth, j = 1, m.end()
        while j < len(text) and depth:
            if text[j] == open_ch:
                depth += 1
            elif text[j] == close_ch:
                depth -= 1
            j += 1
        body = text[m.end():j - 1]
        i = j
        if etype in ("comment", "preamble", "string"):
            continue
        key, _, rest = body.partition(",")
        fields = parse_fields(rest)
        line = text.count("\n", 0, m.start()) + 1
        entries.append({"type": etype, "key": key.strip(), "fields": fields, "line": line})
    return entries


def parse_fields(rest: str) -> dict:
    fields = {}
    k, n = 0, len(rest)
    fpat = re.compile(r"\s*([A-Za-z][A-Za-z0-9_\-]*)\s*=\s*")
    while k < n:
        m = fpat.match(rest, k)
        if not m:
            k += 1
            continue
        name = m.group(1).lower()
        k = m.end()
        if k < n and rest[k] == "{":
            depth, start = 1, k + 1
            k += 1
            while k < n and depth:
                if rest[k] == "{":
                    depth += 1
                elif rest[k] == "}":
                    depth -= 1
                k += 1
            value = rest[start:k - 1]
        elif k < n and rest[k] == '"':
            start = k + 1
            k += 1
            while k < n and rest[k] != '"':
                k += 1
            value = rest[start:k]
            k += 1
        else:
            m2 = re.compile(r"[^,\n]*").match(rest, k)
            value = m2.group(0).strip() if m2 else ""
            k = m2.end() if m2 else k + 1
        fields[name] = re.sub(r"\s+", " ", value).strip()
    return fields


def norm_title(t: str) -> str:
    t = unicodedata.normalize("NFKD", t)
    t = re.sub(r"\\[a-zA-Z]+|[{}$\\]", "", t)
    return re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", t.lower()).strip()


def plain(t: str) -> str:
    return re.sub(r"[{}]", "", t)


def cited_keys(tex: str) -> Counter:
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    keys: Counter = Counter()
    for m in CITE_RE.finditer(tex):
        for k in m.group(1).split(","):
            if k.strip():
                keys[k.strip()] += 1
    return keys


def citing_sentences(tex: str) -> list[tuple[int, str, list[str]]]:
    tex = re.sub(r"(?<!\\)%.*", "", tex)
    offset = tex.index(r"\begin{document}") + len(r"\begin{document}") if r"\begin{document}" in tex else 0
    body = tex[offset:]
    protected = re.sub(
        r"(Fig|Figs|Eq|Eqs|Sec|Secs|Tab|Tabs|Alg|e\.g|i\.e|et al|vs|cf|etc)\.",
        lambda m: m.group(1).replace(".", "\x00") + "\x00",
        body,
    )
    protected = re.sub(r"(?<=\d)\.(?=\d)", "\x00", protected)
    out = []
    for m in re.finditer(r"[^.!?]*?(?:[.!?]\}*(?=\s|$)|$)", protected, flags=re.S):
        sent = m.group(0)
        if not sent.strip() or not CITE_RE.search(sent):
            continue
        keys = []
        for c in CITE_RE.finditer(sent):
            keys += [k.strip() for k in c.group(1).split(",") if k.strip()]
        line_no = tex.count("\n", 0, offset + m.start() + (len(sent) - len(sent.lstrip()))) + 1
        clean = re.sub(r"\s+", " ", sent.replace("\x00", ".")).strip()
        out.append((line_no, clean[:400], keys))
    return out


def venue_of(f: dict) -> str:
    return f.get("journal") or f.get("booktitle") or f.get("school") or f.get("institution") or f.get("publisher") or ""


def is_arxiv_only(e: dict) -> bool:
    f = e["fields"]
    blob = " ".join([venue_of(f), f.get("eprint", ""), f.get("archiveprefix", ""), f.get("url", "")]).lower()
    doi = f.get("doi", "").lower()
    return "arxiv" in blob and (not doi or "10.48550" in doi)


def lookup_links(e: dict) -> list[str]:
    f = e["fields"]
    links = []
    doi = re.sub(r"^https?://(dx\.)?doi\.org/", "", f.get("doi", "").strip())
    if doi:
        links.append(f"https://doi.org/{doi}")
        links.append(f"https://api.crossref.org/works/{doi}")
    title = plain(f.get("title", ""))
    if title:
        links.append(f"https://dblp.org/search?q={quote_plus(title)}")
    return links


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("bib", type=Path, nargs="+", help="一个或多个 .bib 文件")
    ap.add_argument("--tex", type=Path, nargs="*", default=[], help="主稿与补充材料 .tex 文件列表")
    ap.add_argument("--table", type=Path, help="输出元数据逐条核对表 Markdown")
    ap.add_argument("--claims", type=Path, help="输出带引用句子原文诚实度核验表 Markdown")
    args = ap.parse_args()

    entries = []
    for p in args.bib:
        for e in parse_bib(p.read_text(encoding="utf-8", errors="replace")):
            e["file"] = p.name
            entries.append(e)
    print(f"共读取 BibTeX 条目：{len(entries)} 条。\n")

    problems = defaultdict(list)
    key_count = Counter(e["key"] for e in entries)
    for k, c in key_count.items():
        if c > 1:
            problems["重复的 key"].append(f"{k}（出现 {c} 次）")
    by_title = defaultdict(list)
    for e in entries:
        t = norm_title(e["fields"].get("title", ""))
        if t:
            by_title[t].append(e["key"])
    for _, ks in by_title.items():
        if len(set(ks)) > 1:
            problems["同一篇文献定义了多个不同 key"].append("、".join(sorted(set(ks))))

    for e in entries:
        f, k, et = e["fields"], e["key"], e["type"]
        if not f.get("title"):
            problems["缺标题"].append(k)
        if not f.get("author") and not f.get("editor"):
            problems["缺作者"].append(k)
        if not f.get("year") and not f.get("date"):
            problems["缺年份"].append(k)
        if et in ("phdthesis", "mastersthesis", "thesis") and not (f.get("school") or f.get("institution")):
            problems["学位论文缺 school"].append(k)
        elif et in ("article", "inproceedings", "incollection", "conference") and not venue_of(f):
            problems["缺期刊或会议名"].append(k)
        if et in ("article", "inproceedings", "conference") and not (
            f.get("pages") or f.get("articleno") or f.get("eid") or is_arxiv_only(e)
        ):
            problems["缺页码或文章号"].append(k)
        if is_arxiv_only(e):
            problems["只有 arXiv 预印本（请核查是否已正式发表）"].append(k)
        pages = f.get("pages", "")
        if pages and re.search(r"\d+\s*[-–]+\s*\d+", pages):
            a, b = [int(x) for x in re.findall(r"\d+", pages)[:2]]
            if b < a:
                problems["页码起止颠倒"].append(f"{k}（{pages}）")

    if args.tex:
        cited = Counter()
        for p in args.tex:
            cited += cited_keys(p.read_text(encoding="utf-8", errors="replace"))
        defined = set(key_count)
        for k in sorted(set(cited) - defined):
            problems["正文引用了但 .bib 未定义"].append(k)
        for k in sorted(defined - set(cited)):
            problems[".bib 定义了但正文未引用"].append(k)

    order = [
        "重复的 key", "同一篇文献定义了多个不同 key", "正文引用了但 .bib 未定义",
        "缺标题", "缺作者", "缺年份", "学位论文缺 school", "缺期刊或会议名",
        "页码起止颠倒", "缺页码或文章号", "只有 arXiv 预印本（请核查是否已正式发表）",
        ".bib 定义了但正文未引用",
    ]
    if not problems:
        print("[OK] BibTeX 离线结构检查没有发现问题。\n")
    for name in order:
        if problems.get(name):
            print(f"[!] {name}（{len(problems[name])}）：")
            for item in problems[name][:25]:
                print(f"    {item}")
            if len(problems[name]) > 25:
                print(f"    ... 另有 {len(problems[name]) - 25} 条")
            print()

    if args.claims and args.tex:
        titles = {e["key"]: plain(e["fields"].get("title", "")) for e in entries}
        rows = [
            "# 引用描述诚实度核验表", "",
            "逐行核对正文对前人工作的描述是否与被引原文一致（严查 uses->proposes 动词升级与无据断言 fails/ignores）。",
            "结论仅限填：`Supported` / `Overstated` / `Scope-expanded` / `Unsupported` / `Misattributed` / `Unverifiable`。", "",
            "| 位置 | key | 正文原句 | 对这篇文献说了什么 | 原文依据（节/页 + 摘录） | 结论 |",
            "|---|---|---|---|---|---|",
        ]
        cnt = 0
        for p in args.tex:
            for ln, sent, ks in citing_sentences(p.read_text(encoding="utf-8", errors="replace")):
                for k in ks:
                    t = titles.get(k, "未定义")[:35]
                    rows.append(f"| `{p.name}:{ln}` | `{k}` ({t}) | {sent.replace('|', '/')} | | | 待核验 |")
                    cnt += 1
        args.claims.write_text("\n".join(rows) + "\n", encoding="utf-8")
        print(f"[OK] 引用描述核验表已写入：{args.claims}（共 {cnt} 处引用）")

    if args.table:
        rows = [
            "# 文献元数据核对表", "",
            "以出版方正式出版页（Version of Record）为准核对标题、作者、刊名、卷期、页码与 DOI。", "",
            "| key | 类型 | 标题 | 核对链接 | 状态 | 备注 |",
            "|---|---|---|---|---|---|",
        ]
        for e in entries:
            title = plain(e["fields"].get("title", ""))[:65].replace("|", "/")
            links = "<br>".join(lookup_links(e))
            rows.append(f"| `{e['key']}` | {e['type']} | {title} | {links} | 待核对 | |")
        args.table.write_text("\n".join(rows) + "\n", encoding="utf-8")
        print(f"[OK] 元数据核对表已写入：{args.table}")

    return 1 if any(problems.get(n) for n in order[:9]) else 0


if __name__ == "__main__":
    sys.exit(main())
