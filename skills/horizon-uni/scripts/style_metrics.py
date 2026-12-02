#!/usr/bin/env python3
"""SCI / IEEE 英文学术小论文文风、节奏、防补丁腔、受控术语黑名单与 Highlights 审计脚本（Uni v1.0）。

仅依赖 Python 3.9+ 标准库，支持 .tex、.md、.txt。

用法：
  python3 scripts/style_metrics.py paper.tex
  python3 scripts/style_metrics.py revised.tex --compare original.tex --terms notation_terms.md
  python3 scripts/style_metrics.py paper.tex --baseline human_papers_dir/
  python3 scripts/style_metrics.py --highlights highlights.txt
"""
from __future__ import annotations

import argparse
import math
import re
import statistics as st
import sys
import unicodedata
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------- 清洗与正则库

DROP_ENVS = (
    "equation", "equation*", "align", "align*", "gather", "gather*", "multline",
    "multline*", "eqnarray", "eqnarray*", "algorithmic", "algorithm", "algorithm*",
    "algorithm2e", "tabular", "tabular*", "tabularx", "thebibliography",
    "verbatim", "lstlisting", "minted", "IEEEeqnarray", "IEEEeqnarray*",
)
DROP_ARG_CMDS = (
    "label", "ref", "eqref", "autoref", "cref", "Cref", "cite", "citep", "citet", "upcite",
    "includegraphics", "usepackage", "documentclass", "setlength", "cmidrule",
    "url", "hypersetup", "bibliography", "bibliographystyle", "setcounter",
    "begin", "end", "newcommand", "renewcommand", "setlist", "vspace", "hspace",
    "input", "include", "pagestyle", "thispagestyle",
)
ABBREV = {
    "Fig.": "Fig", "Figs.": "Figs", "Eq.": "Eq", "Eqs.": "Eqs", "Sec.": "Sec", "Secs.": "Secs",
    "Tab.": "Tab", "Tabs.": "Tabs", "Alg.": "Alg", "e.g.": "eg", "i.e.": "ie",
    "et al.": "et al", "vs.": "vs", "cf.": "cf", "etc.": "etc", "approx.": "approx",
    "resp.": "resp", "No.": "No",
}
MATH_TOKEN = "MATHTOKEN"
CODE_TOKEN = "CODETOKEN"

CLAIM_OPT = re.compile(r"\\(?:clm|why)\s*\[[^\]]*\]")
PLACEHOLDER_TAG_RE = re.compile(r"\[(?:VERIFY|GAP|TODO|CITE|AUTHOR|PRUNE/SINK)(?:\s*[:：][^\]]*)?\]")

CODE_ID_TEX = re.compile(
    r"\\texttt\{[^{}]*\}|\\verb(\S).*?\1|\\lstinline(\S).*?\2|"
    r"\b[A-Za-z][A-Za-z0-9]*(?:\\_[A-Za-z0-9]+)+(?:\(\))?|(?<!\\)\b[a-z][A-Za-z0-9_]{2,}\(\)"
)
CODE_ID_MD = re.compile(r"`[^`\n]+`|\b[A-Za-z][A-Za-z0-9]*(?:_[A-Za-z0-9]+)+(?:\(\))?|\b[a-z][A-Za-z0-9_]{2,}\(\)")

IMPERATIVE = re.compile(
    r"^(?:Compute|Calculate|Set|Update|Apply|Retain|Freeze|Initiali[sz]e|Iterate|Return|"
    r"Append|Sort|Store|Assign|Increment|Decrement|Discard|Select|Push|Pop|Repeat|Remove|"
    r"Insert|Add|Check|Mark|Reset|Clear|Maintain|Keep|Call|Obtain|Find|Pick|Choose|Fetch|"
    r"Load|Save|Normali[sz]e|Transform|Filter|Downsample|Merge|Build|Construct|Create|"
    r"Generate|Evaluate|Estimate|Solve|Optimi[sz]e|Perform|Run|Replace|Skip|Stop)\b(?!-)"
    r"(?!\s+(?:is|are|was|were|of|rate|rates|step|steps|size|sizes)\b)(?!\s+[A-Z]\b)"
)
SEQUENCE = re.compile(
    r"^(?:First(?:ly)?|Second(?:ly)?|Third(?:ly)?|Then|Next|After that|Afterwards|"
    r"Subsequently|Finally|Lastly)\b(?!-)"
)

STOP = set("""a an the and or but if then than that this these those there here of in on at to for
from by with without into onto over under between among within across through during before after
is are was were be been being am do does did done has have had having it its it's they them their
we our us you your he she his her i me my not no nor so as such can could may might must shall
should will would also only both each every all any some more most less least other another same
very much many few one two three first second which who whom whose what when where why how while
per via up down out off again further once just than too own s t using use used based""".split())

NEGATION = re.compile(r"\b(not|no|without|neither|nor|never|cannot)\b", re.I)
# 注意：有实质机理立意对比的 Rather than / Whereas 属于顶刊高阶修辞，不再误判为负面口癖；仅拦截 AI 绕弯句式 not only / not merely X but Y
NEG_PARALLEL = re.compile(r"\bnot only\b|\bnot\s+(?:merely|just|simply\s+)?(?:\w+\s+){0,5}?but(?:\s+also|\s+rather)?\b", re.I)
TRANSITIONS = re.compile(
    r"\b(moreover|furthermore|additionally|notably|importantly|"
    r"in addition|in summary|overall|in conclusion|it is worth noting)\b",
    re.I,
)
INFLATION = re.compile(
    r"\b(crucial|pivotal|vital|paramount|groundbreaking|comprehensive|holistic|"
    r"meticulous(?:ly)?|seamless(?:ly)?|underscores?|underscoring|highlights?|showcases?|"
    r"testament|delves?|delving|tapestry|leverag(?:e|es|ed|ing)|utili[sz](?:e|es|ed|ing)|intricate|realm)\b",
    re.I,
)
TRAILING_PARTICIPLE = re.compile(
    r",\s+(?:thereby\s+)?(enabling|highlighting|emphasizing|underscoring|reflecting|demonstrating|"
    r"showcasing|illustrating|indicating|suggesting|confirming|ensuring|providing|achieving|facilitating)\b",
    re.I,
)
HEDGE = re.compile(
    r"\b(may|might|could|possibly|potentially|perhaps|likely|probably|appears?|seems?|"
    r"suggests?|to some extent|somewhat)\b",
    re.I,
)
BOOSTER = re.compile(
    r"\b(significantly|substantially|greatly|remarkably|dramatically|considerably|markedly|"
    r"effectively|clearly|obviously|undoubtedly|extremely)\b",
    re.I,
)
STACKED = re.compile(
    r"\b(?:may|might|could|can)\s+(?:possibly|potentially|perhaps|likely|probably)\b|"
    r"\b(?:may|might|could)\s+(?:suggest|indicate|imply)\b|"
    r"\b(?:possibly|potentially)\s+(?:suggest|indicate|imply)\b|"
    r"\bcan\s+(?:effectively|significantly|greatly|substantially|remarkably|dramatically|considerably|well)\b",
    re.I,
)

# Uni 新增：审稿回复式补丁腔（Rebuttal Patch Tone）
PATCH_TONE_RE = re.compile(
    r"\bTo\s+(?:prevent|avoid|preclude)\s+[^.!?\n]{3,65}?\s+from\s+(?:occurring|happening|arising|causing|degrading)\b|"
    r"\bIt\s+(?:should\s+be|is\s+worth|must\s+be)\s+(?:noted|noting|emphasized|emphasizing|clarified|clarifying|pointed\s+out)\s+that\b|"
    r"\bWe\s+(?:do\s+not|did\s+not)\s+(?:ignore|neglect|overlook)\b|"
    r"\bTo\s+avoid\s+(?:potential\s+)?(?:misunderstanding|confusion)\b",
    re.I,
)

# Uni 新增：小节生硬报幕或无铺垫空降定义开头
ABRUPT_OPENING_RE = re.compile(
    r"^\s*(?:In\s+this\s+(?:section|subsection|part|paper)\s*,\s*we\s+(?:introduce|present|describe|detail|discuss|explain)|"
    r"This\s+(?:section|subsection)\s+(?:introduces|presents|describes|details|discusses)|"
    r"Let\s+(?:\$[^$\n]+\$|\\[a-zA-Z]+|[A-Za-z])\s+(?:denote|be|represent)\b)",
    re.I,
)

# Uni 新增：正文防御性自贬词
DEFENSIVE_EN_RE = re.compile(
    r"\b(?:unfortunately|regrettably|suffers?\s+from\s+(?:severe|serious|inherent)|"
    r"completely\s+fails?|fails?\s+completely|we\s+do\s+not\s+claim\s+that)\b",
    re.I,
)


def strip_comments(text: str) -> str:
    out = list(text)
    i, n = 0, len(text)
    while i < n:
        if text[i] == "\\":
            i += 2
            continue
        if text[i] == "%":
            j = text.find("\n", i)
            j = n if j == -1 else j
            for k in range(i, j):
                out[k] = " "
            i = j
            continue
        i += 1
    return "".join(out)


def find_brace_end(text: str, start: int) -> int:
    depth = 0
    i, n = start, len(text)
    while i < n:
        if text[i] == "\\":
            i += 2
            continue
        if text[i] == "{":
            depth += 1
        elif text[i] == "}":
            depth -= 1
            if depth == 0:
                return i
        i += 1
    return n - 1


def drop_command_args(text: str, cmd: str) -> str:
    pat = re.compile(r"\\" + cmd + r"\*?\s*(\[[^\]]*\])?\s*\{")
    out, pos = [], 0
    while True:
        m = pat.search(text, pos)
        if not m:
            out.append(text[pos:])
            return "".join(out)
        out.append(text[pos:m.start()])
        end = find_brace_end(text, m.end() - 1)
        pos = end + 1


def clean_tex(text: str) -> str:
    t = strip_comments(text)
    if r"\begin{document}" in t:
        t = t.split(r"\begin{document}", 1)[1]
    t = CLAIM_OPT.sub(" ", t)
    t = PLACEHOLDER_TAG_RE.sub(" ", t)
    for end_tok in (r"\bibliographystyle", r"\bibliography{", r"\begin{thebibliography}"):
        if end_tok in t:
            t = t.split(end_tok, 1)[0]
    for env in DROP_ENVS:
        e = re.escape(env)
        t = re.sub(r"\\begin\{" + e + r"\}.*?\\end\{" + e + r"\}", " ", t, flags=re.S)
    t = CODE_ID_TEX.sub(" " + CODE_TOKEN + " ", t)
    t = re.sub(r"\\\[.*?\\\]", " ", t, flags=re.S)
    t = re.sub(r"\$\$.*?\$\$", " ", t, flags=re.S)
    t = re.sub(r"(?<!\\)\$[^$]*?(?<!\\)\$", " " + MATH_TOKEN + " ", t, flags=re.S)
    t = re.sub(r"(Fig\.|Figs\.|Figure|Figures|Table|Tables|Algorithm|Section|Sec\.|Eq\.)\s*~?\s*\\(ref|eqref)\{[^}]*\}",
               r"\1 N", t)
    for cmd in DROP_ARG_CMDS:
        t = drop_command_args(t, cmd)
    t = t.replace("---", " EMDASH ").replace("\u2014", " EMDASH ")
    t = t.replace(r"\,", " ").replace("~", " ").replace("--", "-").replace(r"\%", "%")
    t = re.sub(
        r"\\(textbf|textit|emph|textsc|texttt|mathrm|caption|captionof|footnote|underline)\*?\s*",
        lambda m: " BOLDMARK " if m.group(1) == "textbf" else " ",
        t,
    )
    t = re.sub(r"\\[a-zA-Z@]+\*?", " ", t)
    t = re.sub(r"[{}\[\]]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def clean_md(text: str) -> str:
    t = re.sub(r"```.*?```", " ", text, flags=re.S)
    t = re.sub(r"(?m)^[ \t]*(?:\|.*\|[ \t]*|-{3,}[ \t]*)$", " ", t)
    t = re.sub(r"!?\[[^\]]*\]\([^)\n]*\)", " ", t)
    t = CLAIM_OPT.sub(" ", t)
    t = PLACEHOLDER_TAG_RE.sub(" ", t)
    t = re.sub(r"\\(?:clm|why)(?![A-Za-z])", " ", t)
    t = CODE_ID_MD.sub(" " + CODE_TOKEN + " ", t)
    t = re.sub(r"\$\$.*?\$\$", " ", t, flags=re.S)
    t = re.sub(r"(?<!\\)\$[^$\n]+?(?<!\\)\$", " " + MATH_TOKEN + " ", t)
    t = t.replace("\u2014", " EMDASH ").replace("---", " EMDASH ")
    t = re.sub(r"\*\*([^*]+)\*\*", r" BOLDMARK \1", t)
    t = re.sub(r"^\s*([-*+]|\d+\.)\s+", " ", t, flags=re.M)
    t = re.sub(r"[#>*_`|{}]", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def split_sections(raw: str, kind: str) -> list[tuple[str, str]]:
    if kind == "tex":
        body = strip_comments(raw)
        if r"\begin{document}" in body:
            body = body.split(r"\begin{document}", 1)[1]
        for end_tok in (r"\bibliographystyle", r"\bibliography{", r"\begin{thebibliography}"):
            if end_tok in body:
                body = body.split(end_tok, 1)[0]
        parts = []
        abs_m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", body, flags=re.S)
        if abs_m:
            parts.append(("Abstract", abs_m.group(1)))
            body = body[abs_m.end():]
        chunks = re.split(r"\\section\*?\{([^}]*)\}", body)
        if chunks[0].strip() and not abs_m:
            parts.append(("(front)", chunks[0]))
        for i in range(1, len(chunks), 2):
            parts.append((chunks[i], chunks[i + 1]))
        return [(n, clean_tex(r)) for n, r in parts]
    chunks = re.split(r"^#{1,2}\s+(.*)$", raw, flags=re.M)
    parts = [("(front)", chunks[0])] if chunks[0].strip() else []
    for i in range(1, len(chunks), 2):
        parts.append((chunks[i].strip(), chunks[i + 1]))
    return [(n, clean_md(r)) for n, r in parts]


def syllables(word: str) -> int:
    w = word.lower()
    if len(w) <= 3:
        return 1
    w = re.sub(r"(?:[^laeiouy]es|ed|[^laeiouy]e)$", "", w)
    w = re.sub(r"^y", "", w)
    return max(1, len(re.findall(r"[aeiouy]{1,2}", w)))


def sentences(text: str) -> list[str]:
    for k, v in ABBREV.items():
        text = text.replace(k, v)
    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z(\"'])", text)
    return [p for p in parts if len(re.findall(r"[A-Za-z]{2,}", p)) >= 3]


def words(text: str) -> list[str]:
    toks = re.findall(r"[A-Za-z][A-Za-z\-']*", text)
    return [w for w in toks if w not in (MATH_TOKEN, "EMDASH", "BOLDMARK", CODE_TOKEN)]


def measure(text: str) -> dict:
    W = words(text)
    n = len(W)
    S = sentences(text)
    lens = [len(words(s)) for s in S] or [0]
    clean = [s for s in S if MATH_TOKEN not in s and not re.search(r"\d", s)]
    cw = [w for s in clean for w in words(s)]
    fre = None
    if len(clean) >= 5 and cw:
        asl = len(cw) / len(clean)
        asw = sum(syllables(w) for w in cw) / len(cw)
        fre = 206.835 - 1.015 * asl - 84.6 * asw
    per_k = (lambda c: 1000.0 * c / n) if n else (lambda c: 0.0)
    content = Counter(w.lower() for w in W if w.lower() not in STOP and len(w) > 2)
    return {
        "words": n,
        "sentences": len(S),
        "mean_len": st.mean(lens),
        "sd_len": st.pstdev(lens),
        "long_pct": 100.0 * sum(l > 35 for l in lens) / max(1, len(S)),
        "fre": fre,
        "fre_n": len(clean),
        "semicolon_k": per_k(text.count(";")),
        "emdash_k": per_k(text.count("EMDASH")),
        "colon_k": per_k(text.count(":")),
        "bold_k": per_k(text.count("BOLDMARK")),
        "negation_k": per_k(len(NEGATION.findall(text))),
        "neg_parallel_k": per_k(len(NEG_PARALLEL.findall(text))),
        "transition_k": per_k(len(TRANSITIONS.findall(text))),
        "inflation_k": per_k(len(INFLATION.findall(text))),
        "trailing_part_k": per_k(len(TRAILING_PARTICIPLE.findall(text))),
        "hedge_k": per_k(len(HEDGE.findall(text))),
        "booster_k": per_k(len(BOOSTER.findall(text))),
        "stacked_k": per_k(len(STACKED.findall(text))),
        "stacked_list": [(m.group(0), s) for s in S for m in [STACKED.search(s)] if m],
        "imperative_k": per_k(sum(bool(IMPERATIVE.match(s)) for s in S)),
        "sequence_k": per_k(sum(bool(SEQUENCE.match(s)) for s in S)),
        "code_k": per_k(text.count(CODE_TOKEN)),
        "inline_math_k": per_k(text.count(MATH_TOKEN)),
        "imperative_list": [s for s in S if IMPERATIVE.match(s)],
        "content": content,
    }


ROWS = [
    ("words", "词数", "{:.0f}"),
    ("sentences", "句数", "{:.0f}"),
    ("mean_len", "平均句长（词）", "{:.1f}"),
    ("sd_len", "句长标准差（呼吸感）", "{:.1f}"),
    ("long_pct", "超过 35 词的句子（%）", "{:.0f}"),
    ("fre", "Flesch 易读度*", "{:.1f}"),
    ("semicolon_k", "分号 / 千词", "{:.1f}"),
    ("emdash_k", "破折号 / 千词", "{:.1f}"),
    ("colon_k", "冒号 / 千词", "{:.1f}"),
    ("bold_k", "加粗 / 千词", "{:.1f}"),
    ("negation_k", "否定词 / 千词", "{:.1f}"),
    ("neg_parallel_k", "口癖绕弯(not only/but) / 千词", "{:.1f}"),
    ("transition_k", "空过渡词 / 千词", "{:.1f}"),
    ("inflation_k", "AI 塑料拔高词 / 千词", "{:.1f}"),
    ("trailing_part_k", "句尾伴随分词(thereby V-ing)/千词", "{:.1f}"),
    ("hedge_k", "限定词 / 千词", "{:.1f}"),
    ("booster_k", "程度副词 / 千词", "{:.1f}"),
    ("stacked_k", "叠加或矛盾强度词 / 千词", "{:.1f}"),
    ("imperative_k", "句首祈使动词 / 千词", "{:.1f}"),
    ("sequence_k", "First/Then/Next 句首 / 千词", "{:.1f}"),
    ("code_k", "代码标识符 / 千词", "{:.1f}"),
    ("inline_math_k", "行内公式 / 千词", "{:.1f}"),
]


def width(text: str) -> int:
    return sum(2 if unicodedata.east_asian_width(ch) in "WF" else 1 for ch in text)


def ljust(text: str, n: int) -> str:
    return text + " " * max(0, n - width(text))


def rjust(text: str, n: int) -> str:
    return " " * max(0, n - width(text)) + text


def fmt(v, f):
    return "-" if v is None else f.format(v)


def load(path: Path) -> tuple[str, str]:
    raw = path.read_text(encoding="utf-8", errors="replace")
    kind = "tex" if path.suffix.lower() == ".tex" else "md"
    return raw, kind


def full_text(raw: str, kind: str) -> str:
    return " ".join(t for _, t in split_sections(raw, kind))


# ---------------------------------------------------------------- Uni 专项诊断探针

def uni_structural_diagnostics(raw: str, kind: str) -> dict:
    src = strip_comments(raw) if kind == "tex" else raw
    lines = src.splitlines()

    unresolved_tags = []
    tablenotes_lines = []
    patch_hits = []
    defensive_hits = []
    abrupt_openings = []
    long_parens = []
    monotonous_paras = []

    body_start = 0
    body_end = len(lines)
    if kind == "tex":
        for idx, ln in enumerate(lines):
            if r"\begin{document}" in ln:
                body_start = idx
                break
        for idx in range(body_start, len(lines)):
            if re.search(r"\\(?:bibliography\{|begin\{thebibliography\}|end\{document\})", lines[idx]):
                body_end = idx
                break

    for idx in range(body_start, body_end):
        ln = lines[idx]
        for mtg in PLACEHOLDER_TAG_RE.finditer(ln):
            unresolved_tags.append((idx + 1, mtg.group(0)))
        if r"\begin{tablenotes}" in ln:
            tablenotes_lines.append(idx + 1)
        clean_ln = PLACEHOLDER_TAG_RE.sub(" ", CLAIM_OPT.sub(" ", ln))
        for mp in PATCH_TONE_RE.finditer(clean_ln):
            patch_hits.append((idx + 1, mp.group(0)))
        for md in DEFENSIVE_EN_RE.finditer(clean_ln):
            defensive_hits.append((idx + 1, md.group(0)))
        # 检查过长解释性括号（>12 个英文词的括号插入语）
        no_math_ln = re.sub(r"\$[^$\n]*\$", " ", clean_ln)
        for mpar in re.finditer(r"\(([^()\n]{55,})\)", no_math_ln):
            if len(re.findall(r"[A-Za-z]{2,}", mpar.group(1))) >= 10 and "cite" not in mpar.group(1):
                long_parens.append((idx + 1, mpar.group(0)[:75] + "…"))

    # 检查小节第一句是否生硬报幕或空降 Let X denote（跳过紧跟 \section 后的子标题行）
    body_text = "\n".join(lines[body_start:body_end])
    sub_pat = (
        re.compile(r"\\(?:sub)*section\*?\{([^}]*)\}(?:\s*\\label\{[^}]*\})*\s*\n+[ \t]*(?!\\(?:sub)*section)([^\n]+)", re.M)
        if kind == "tex"
        else re.compile(r"^(#{1,3})\s+([^\n]+)\n+(?:[ \t]*\n)*[ \t]*(?!#)([^\n]+)", re.M)
    )
    for ms in sub_pat.finditer(body_text):
        sec_title = ms.group(1) if kind == "tex" else ms.group(2)
        first_chunk = (ms.group(2) if kind == "tex" else ms.group(3)).strip()
        first_chunk = re.sub(r"^\\(?:clm|why)(?:\[[^\]]*\])?\{", "", first_chunk)
        if ABRUPT_OPENING_RE.match(first_chunk):
            ln_no = body_start + body_text.count("\n", 0, ms.start()) + 1
            abrupt_openings.append((ln_no, sec_title.strip(), first_chunk[:85]))

    # 检查连续匀速句段落（>=4 句全部卡在 [22, 34] 词且标准差 < 3.5）
    paras = re.split(r"\n\s*\n", body_text)
    pos_cursor = 0
    for para in paras:
        idx_p = body_text.find(para, pos_cursor)
        pos_cursor = max(pos_cursor, idx_p + len(para))
        cleaned_p = clean_tex(para) if kind == "tex" else clean_md(para)
        psents = sentences(cleaned_p)
        plens = [len(words(s)) for s in psents]
        if len(plens) >= 4:
            for k in range(len(plens) - 3):
                win = plens[k:k + 4]
                if all(22 <= w <= 34 for w in win) and st.pstdev(win) < 3.5:
                    ln_no = body_start + body_text.count("\n", 0, max(0, idx_p)) + 1
                    monotonous_paras.append((ln_no, win, psents[k][:80]))
                    break

    return {
        "unresolved_tags": unresolved_tags,
        "tablenotes": tablenotes_lines,
        "patch_hits": patch_hits,
        "defensive_hits": defensive_hits,
        "abrupt_openings": abrupt_openings,
        "long_parens": long_parens,
        "monotonous_paras": monotonous_paras,
    }


def code_identifiers(raw: str, kind: str) -> list[str]:
    if kind == "tex":
        src = strip_comments(raw)
        if r"\begin{document}" in src:
            src = src.split(r"\begin{document}", 1)[1]
        for end_tok in (r"\bibliographystyle", r"\bibliography{", r"\begin{thebibliography}"):
            if end_tok in src:
                src = src.split(end_tok, 1)[0]
        for env in DROP_ENVS:
            e = re.escape(env)
            src = re.sub(r"\\begin\{" + e + r"\}.*?\\end\{" + e + r"\}", " ", src, flags=re.S)
        src = re.sub(r"\$\$?.*?\$\$?|\\\[.*?\\\]", " ", src, flags=re.S)
        src = re.sub(r"\\(?:usepackage|input|include|includegraphics|bibliography|label|ref|eqref|cite[a-zA-Z]*)\*?(?:\[[^\]]*\])*\{[^{}]*\}", " ", src)
        rx = CODE_ID_TEX
    else:
        src = re.sub(r"```.*?```|\$\$?.*?\$\$?|!?\[[^\]]*\]\([^)\n]*\)", " ", raw, flags=re.S)
        rx = CODE_ID_MD
    seen: list[str] = []
    for mt in rx.finditer(src):
        token = mt.group(0)
        if token not in seen:
            seen.append(token)
    return seen


DISPLAY_ENVS = (
    "equation", "equation*", "align", "align*", "gather", "gather*", "multline", "multline*",
    "eqnarray", "eqnarray*", "IEEEeqnarray", "IEEEeqnarray*",
)


def display_math_report(raw: str) -> None:
    src = strip_comments(raw)
    names = "|".join(re.escape(e) for e in DISPLAY_ENVS)
    pattern = re.compile(r"\\begin\{(" + names + r")\}(.*?)\\end\{\1\}|\\\[(.*?)\\\]", re.S)
    missing, split_where = [], []
    total = 0
    for m in pattern.finditer(src):
        total += 1
        body = m.group(2) if m.group(1) else m.group(3)
        body = re.sub(r"\\label\{[^}]*\}|\\nonumber|\\notag|\\(?:,|;|:|!|quad|qquad)|~", " ", body)
        body = body.rstrip()
        line = src.count("\n", 0, m.start()) + 1
        after = src[m.end():m.end() + 200]
        nxt = re.match(r"(\s*)(\S+)", after)
        blank_before_next = bool(nxt and nxt.group(1).count("\n") >= 2)
        next_word = nxt.group(2) if nxt else ""
        if body and body[-1] not in ".,;":
            hint = f"后文接 {next_word}，通常加逗号" if next_word[:1].islower() else "句子在此结束则加句号"
            missing.append((line, hint))
        if blank_before_next and re.match(r"(where|with|which|and|for|in)\b", next_word):
            split_where.append((line, next_word))
    if not total:
        return
    print(f"行间公式标点（共 {total} 个行间公式）")
    if not missing and not split_where:
        print("  没有发现问题。\n")
        return
    for line, hint in missing:
        print(f"  第 {line} 行：公式末尾缺少句读标点（{hint}）")
    for line, word in split_where:
        print(f"  第 {line} 行：公式后多出空行再接 \"{word}\"（会导致异常首行缩进，请删掉空行）")
    print()


@dataclass
class ControlledTerm:
    locked: str
    blacklist: list[str] = field(default_factory=list)


@dataclass
class SymbolDef:
    scope: str
    latex: str
    meaning: str


def parse_terms_file(terms_path: Path) -> tuple[list[ControlledTerm], list[SymbolDef]]:
    """同时兼容纯文本 terms.txt（每行一词）与 Markdown 受控术语/符号锁死表。"""
    lines = terms_path.read_text(encoding="utf-8", errors="replace").splitlines()
    has_md_table = any(l.strip().startswith("|") for l in lines)
    if not has_md_table:
        cts = [ControlledTerm(l.strip()) for l in lines if l.strip() and not l.strip().startswith("#")]
        return cts, []

    cts: list[ControlledTerm] = []
    syms: list[SymbolDef] = []
    mode = None
    for raw in lines:
        ln = raw.strip()
        if not ln.startswith("|") or re.match(r"^\|\s*:?-{2,}", ln):
            continue
        cols = [c.strip() for c in ln.strip("|").split("|")]
        if len(cols) >= 3 and ("Locked Term" in cols[0] or "标准" in cols[0] or "术语" in cols[0]):
            mode = "terms"
            continue
        if len(cols) >= 3 and ("Scope" in cols[0] or "作用域" in cols[0]) and ("Symbol" in cols[1] or "符号" in cols[1]):
            mode = "symbols"
            continue
        if mode == "terms" and len(cols) >= 3:
            locked = cols[0].strip("` ")
            raw_bl = cols[2].strip("` ")
            bl = [] if raw_bl in ("-", "—", "None", "无", "") else [
                x.strip() for x in re.split(r"[,，、;/]", raw_bl) if x.strip() and x.strip() != "-"
            ]
            if locked:
                cts.append(ControlledTerm(locked, bl))
        elif mode == "symbols" and len(cols) >= 3:
            sc, ltx, mn = cols[0].strip("` "), cols[1].strip("`$ "), cols[2].strip()
            if sc and ltx:
                syms.append(SymbolDef(sc, ltx, mn))
    return cts, syms


def term_and_notation_report(raw: str, kind: str, terms_path: Path) -> None:
    cts, syms = parse_terms_file(terms_path)
    src = strip_comments(raw) if kind == "tex" else raw
    lines = src.splitlines()
    sec_at = []
    current = "(front)"
    for line in lines:
        m = re.search(r"\\section\*?\{([^}]*)\}|^#{1,2}\s+(.*)$|\\begin\{abstract\}", line)
        if m:
            current = m.group(1) or m.group(2) or "Abstract"
        sec_at.append(current)
    start = 0
    end = len(lines)
    if kind == "tex":
        for i, line in enumerate(lines):
            if r"\begin{document}" in line:
                start = i
                break
        for i in range(start, len(lines)):
            if re.search(r"\\(?:bibliography\{|begin\{thebibliography\})", lines[i]):
                end = i
                break

    if cts:
        print("受控术语首次出现位置（请确认在该行或之前已完成定义）")
        print(ljust("锁定术语", 32) + rjust("次数", 6) + rjust("首次出现行", 12) + "  所在章节")
        blacklist_hits = []
        for ct in cts:
            pat = re.compile(r"\b" + re.escape(ct.locked) + r"\b", re.I)
            first, count = None, 0
            for i in range(start, end):
                hits = len(pat.findall(lines[i]))
                if hits and first is None:
                    first = i
                count += hits
            where = (rjust(str(first + 1), 12) + "  " + sec_at[first]) if first is not None else (rjust("-", 12) + "  未找到")
            print(ljust(ct.locked[:32], 32) + rjust(str(count), 6) + where)
            for bad in ct.blacklist:
                bpat = re.compile(r"\b" + re.escape(bad) + r"\b", re.I)
                for i in range(start, end):
                    if bpat.search(lines[i]):
                        blacklist_hits.append((i + 1, bad, ct.locked, lines[i].strip()[:70]))
        print()
        if blacklist_hits:
            print(f"[!] 命中受控术语【黑名单同义混用词】（共 {len(blacklist_hits)} 处）：")
            for lno, bad, good, snip in blacklist_hits[:10]:
                print(f"  第 {lno} 行：`{bad}` -> 请统一改为锁定术语 `{good}` | {snip}")
            print()

    # 检查数学符号风格一致性（排除左上角标靶标系 {}^{T}，精准识别转置 ^T vs ^\top）
    math_blobs = re.findall(
        r"\\begin\{(?:equation|align|gather|multline)\*?\}.*?\\end\{(?:equation|align|gather|multline)\*?\}|"
        r"\\\[.*?\\\]|\$\$.*?\$\$|(?<!\\)\$[^$\n]+?(?<!\\)\$",
        "\n".join(lines[start:end]),
        flags=re.S,
    )
    math_only = "\n".join(math_blobs)
    if math_only:
        if re.search(r"\^\{\\top\}|\^\\top", math_only) and re.search(r"(?<!\{\})\^\{?T\}?(?![a-zA-Z])", math_only):
            print("[!] 数学记号混用预警：文中同时出现了转置符号 `^\\top` 与 `^T`，请统一为一种。\n")
        if re.search(r"\^\{\\wedge\}|\^\\wedge", math_only) and re.search(r"\\lfloor.*?\\rfloor_\{?\\times\}?", math_only):
            print("[!] 数学记号混用预警：文中同时混用了反对称算子 `(\\cdot)^\\wedge` 与 `\\lfloor\\cdot\\rfloor_\\times`。\n")

    if syms:
        by_sym: dict[str, list[SymbolDef]] = {}
        for s in syms:
            for tok in [x.strip() for x in s.latex.split(",") if x.strip()]:
                by_sym.setdefault(tok, []).append(s)
        conflicts = [(k, v) for k, v in by_sym.items() if len({x.scope for x in v}) > 1]
        if conflicts:
            print("[!] 符号账本跨节撞车预警：")
            for k, v in conflicts:
                print(f"  符号 `${k}$` 在不同作用域重复定义：{[(x.scope, x.meaning) for x in v]}")
            print()


def check_highlights_file(hpath: Path, limit: int = 85) -> int:
    lines = [
        re.sub(r"^\s*(?:[-*•]|\d+[\.\)]|\(\d+\))\s*", "", l).strip()
        for l in hpath.read_text(encoding="utf-8", errors="replace").splitlines()
        if l.strip() and not l.strip().startswith("#")
    ]
    print(f"=== Journal Highlights 字符预算实测（上限 <= {limit} 字符，含空格）===")
    over = 0
    for idx, h in enumerate(lines, 1):
        n = len(h)
        if n > limit:
            over += 1
            status = f"超限 +{n - limit}"
        else:
            status = "通过"
        print(f"  H{idx} [{n:2d}/{limit} chars | {status}]: {h}")
    print()
    return 1 if over else 0


def print_sections(raw: str, kind: str) -> None:
    secs = split_sections(raw, kind)
    print("各节指标")
    print(ljust("章节", 22) + rjust("词数", 7) + rjust("平均句长", 10) + rjust(">35词%", 8)
          + rjust("易读度*", 9) + rjust("分号/千词", 11) + rjust("拔高词/千词", 12))
    for name, text in secs:
        m = measure(text)
        if m["words"] == 0:
            continue
        print(ljust(name[:22], 22) + rjust(f"{m['words']}", 7) + rjust(f"{m['mean_len']:.1f}", 10)
              + rjust(f"{m['long_pct']:.0f}", 8) + rjust(fmt(m['fre'], '{:.1f}'), 9)
              + rjust(f"{m['semicolon_k']:.1f}", 11) + rjust(f"{m['inflation_k']:.1f}", 12))
    print()


def top_words(m: dict, k: int = 15) -> str:
    n = max(1, m["words"])
    return ", ".join(f"{w} {1000 * c / n:.1f}" for w, c in m["content"].most_common(k))


def over_represented(m: dict, base: dict, k: int = 15, min_count: int = 5) -> list[tuple[str, int, float]]:
    n, bn = max(1, m["words"]), max(1, base["words"])
    out = []
    for w, c in m["content"].items():
        if c < min_count:
            continue
        rate = c / n
        brate = (base["content"].get(w, 0) + 0.5) / bn
        out.append((w, c, rate / brate))
    out = [x for x in out if x[2] >= 1.5]
    out.sort(key=lambda x: -x[2])
    return out[:k]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=Path, nargs="?", help="要统计的稿件 (.tex / .md / .txt)")
    ap.add_argument("--compare", type=Path, help="用来对比的改前原稿")
    ap.add_argument("--baseline", type=Path, help="同领域人写论文目录（.tex/.md/.txt）")
    ap.add_argument("--terms", type=Path, help="受控术语与符号账本（支持 Markdown 表或每行一词的 .txt）")
    ap.add_argument("--highlights", type=Path, help="单独核验期刊 Highlights 文本文件每条是否 <= 85 字符")
    args = ap.parse_args()

    rc = 0
    if args.highlights:
        rc = check_highlights_file(args.highlights)
        if not args.file:
            return rc

    if not args.file:
        ap.print_help()
        return 1

    raw, kind = load(args.file)
    m = measure(full_text(raw, kind))
    cols = [("本文件", m)]
    if args.compare:
        craw, ckind = load(args.compare)
        cols.insert(0, ("原文", measure(full_text(craw, ckind))))
    base = None
    if args.baseline:
        files = [p for p in sorted(args.baseline.rglob("*")) if p.suffix.lower() in (".tex", ".md", ".txt")]
        if not files:
            print(f"在 {args.baseline} 里没有找到 .tex/.md/.txt 文件", file=sys.stderr)
            return 1
        base = measure(" ".join(full_text(*load(p)) for p in files))
        cols.append((f"基准（{len(files)} 篇）", base))

    print(f"================ Uni 小论文文风与结构诊断：{args.file} ================\n")
    print_sections(raw, kind)
    print("全文指标")
    header = ljust("指标", 32) + "".join(rjust(c[0], 14) for c in cols)
    if base:
        header += rjust("与基准之比", 14)
    print(header)
    for key, label, f in ROWS:
        line = ljust(label, 32) + "".join(rjust(fmt(c[1][key], f), 14) for c in cols)
        if base and key.endswith("_k"):
            b = base[key]
            ratio = m[key] / b if b else (math.inf if m[key] else 1.0)
            flag = "  <-- 请检查" if ratio >= 2 and m[key] >= 1 else ""
            line += rjust("无穷" if ratio == math.inf else f"{ratio:.1f} 倍", 14) + flag
        print(line)
    print(f"\n* Flesch 易读度参与计算句数：{m['fre_n']} / {m['sentences']}（仅作版本间相对对比）。\n")

    diag = uni_structural_diagnostics(raw, kind)
    if diag["unresolved_tags"]:
        print(f"[!] 待作者拍板显式标签（投稿前须清零，共 {len(diag['unresolved_tags'])} 处）：")
        for lno, tg in diag["unresolved_tags"][:10]:
            print(f"  第 {lno} 行：{tg}")
        print()
    if diag["patch_hits"]:
        print(f"[!] 检出审稿回复式【补丁腔 / Rebuttal Patch】（请按 writing_model 第六节无痕内生融合，共 {len(diag['patch_hits'])} 处）：")
        for lno, hit in diag["patch_hits"][:8]:
            print(f"  第 {lno} 行：`{hit}`")
        print()
    if diag["abrupt_openings"]:
        print(f"[!] 小节开头生硬报幕或空降符号（请改为承上启下两句因果桥，共 {len(diag['abrupt_openings'])} 处）：")
        for lno, sec, fst in diag["abrupt_openings"][:8]:
            print(f"  第 {lno} 行 [{sec}]：`{fst}…`")
        print()
    if diag["defensive_hits"] or diag["tablenotes"]:
        print("[!] 防御性自贬表述或残留 tablenotes（请转化为客观物理边界并清空表底免责）：")
        for lno, hit in diag["defensive_hits"][:8]:
            print(f"  第 {lno} 行：防御词 `{hit}`")
        for lno in diag["tablenotes"]:
            print(f"  第 {lno} 行：残留 `\\begin{{tablenotes}}` 环境")
        print()
    if diag["monotonous_paras"]:
        print(f"[!] 匀速节拍器段落预警（连续 >=4 句词数全挤在 22~34 词窄带，建议穿插 10~16 词脆短句，共 {len(diag['monotonous_paras'])} 处）：")
        for lno, win, snip in diag["monotonous_paras"][:6]:
            print(f"  第 {lno} 行附近（连续句长 {win} 词）：{snip}…")
        print()
    if diag["long_parens"]:
        print(f"[!] 句中超长解释性括号（建议拆为独立从句或删除冗余解释，共 {len(diag['long_parens'])} 处）：")
        for lno, par in diag["long_parens"][:6]:
            print(f"  第 {lno} 行：{par}")
        print()

    print("出现最多的实词（每千词次数）：")
    print("  " + top_words(m) + "\n")
    if m["stacked_list"]:
        print("叠加限定（may potentially）或矛盾强度套话（can effectively），请按 claims.md 换为范围+数字：")
        for phrase, sent in m["stacked_list"][:8]:
            print(f"  [{phrase}] {sent[:135]}…")
        print()
    ids = code_identifiers(raw, kind)
    if m["imperative_list"] or ids:
        print("代码说明书式叙述信号（请按 drafting.md 第三节将流程与底层管线下沉至算法框/参数表）：")
        for sent in m["imperative_list"][:6]:
            shown = sent.replace(MATH_TOKEN, "$…$").replace(CODE_TOKEN, "`…`")
            print("  [祈使句首] " + shown[:135])
        if ids:
            print("  [正文代码标识符] " + "，".join(ids[:15]))
        print()

    if args.compare:
        o = cols[0][1]
        on, nn = max(1, o["words"]), max(1, m["words"])
        changes = []
        for w in set(o["content"]) | set(m["content"]):
            a, b = 1000 * o["content"].get(w, 0) / on, 1000 * m["content"].get(w, 0) / nn
            if max(o["content"].get(w, 0), m["content"].get(w, 0)) >= 4 and abs(b - a) >= 0.3:
                changes.append((b - a, w, a, b))
        changes.sort()
        drops = [c for c in changes if c[0] < 0][:8]
        rises = [c for c in reversed(changes) if c[0] > 0][:8]
        print("减少最多的词（每千词）：" + ("，".join(f"{w} {a:.1f}->{b:.1f}" for _, w, a, b in drops) or "无"))
        print("增加最多的词（每千词）：" + ("，".join(f"{w} {a:.1f}->{b:.1f}" for _, w, a, b in rises) or "无") + "\n")

    if base:
        print("相对人写基准明显偏多的词（次数，倍数）：")
        print("  " + ("，".join(f"{w} {c}（{r:.1f} 倍）" for w, c, r in over_represented(m, base)) or "无") + "\n")

    if kind == "tex":
        display_math_report(raw)
    if args.terms:
        term_and_notation_report(raw, kind, args.terms)
    return rc


if __name__ == "__main__":
    sys.exit(main())
