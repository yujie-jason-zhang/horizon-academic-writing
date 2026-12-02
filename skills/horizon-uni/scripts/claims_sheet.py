#!/usr/bin/env python3
"""Uni 主张（\\clm）与机理解释（\\why）锚点汇总、跨节同编号数字核对与一键标记剥离脚本。

仅依赖 Python 3.9+ 标准库，支持 .tex、.md、.txt。

用法：
  python3 scripts/claims_sheet.py paper.tex
  python3 scripts/claims_sheet.py paper.tex --sheet claim_sheet.md --check-numbers
  python3 scripts/claims_sheet.py paper.tex --strip paper_clean.tex
"""
from __future__ import annotations

import argparse
import bisect
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

KIND = {"clm": "主张", "why": "解释"}
MARK_RE = re.compile(r"\\(clm|why)(?![A-Za-z@])")
ID_RE = re.compile(r"^\s*(C\d[\dA-Za-z\-_]*)\s*(?::\s*(.*))?$", re.S)

HEDGE_RE = re.compile(
    r"\b(may|might|could|can|possibly|potentially|perhaps|likely|probably|appears?|seems?|"
    r"suggests?|indicates?|tends? to|to some extent|somewhat|generally|relatively)\b",
    re.I,
)
BOOSTER_RE = re.compile(
    r"\b(significantly|substantially|greatly|remarkably|dramatically|considerably|markedly|"
    r"effectively|highly|extremely|clearly|obviously|undoubtedly|superior|excellent|"
    r"outstanding|impressive)\b",
    re.I,
)
ABSOLUTE_RE = re.compile(
    r"\b(first|novel|state-of-the-art|SOTA|always|never|guarantees?|ensures?|proves?|zero-drift)\b",
    re.I,
)
FIGTAB_RE = re.compile(r"\b(Tab|Table|Fig|Figure)\b", re.I)

STRONG_RE = re.compile(
    r"\b(outperform\w*|superior|state-of-the-art|SOTA|first|novel|guarantee\w*|ensures?|"
    r"prove[sn]?|demonstrat\w+|significant(?:ly)?|substantial(?:ly)?|remarkabl\w*|"
    r"dramatic(?:ally)?|effective(?:ly)?)\b",
    re.I,
)
INTERP_RE = re.compile(
    r"\b(because|due to|attribut\w+|we show|this shows|this indicates|this suggests|"
    r"which indicates|which suggests|consistently|implies)\b",
    re.I,
)
STACKED_RE = re.compile(
    r"\b(?:may|might|could|can)\s+(?:possibly|potentially|perhaps|likely|probably)\b|"
    r"\b(?:may|might|could)\s+(?:suggest|indicate|imply)\b|"
    r"\bcan\s+(?:effectively|significantly|greatly|substantially|remarkably)\b",
    re.I,
)
RESULT_SECTIONS = re.compile(
    r"abstract|intro|experiment|result|evaluat|discussion|conclusion|summary|"
    r"limitation|ablation|analysis|comparison|front",
    re.I,
)

MASK_ENVS = (
    "equation", "equation*", "align", "align*", "gather", "gather*", "multline", "multline*",
    "eqnarray", "eqnarray*", "IEEEeqnarray", "IEEEeqnarray*", "tabular", "tabular*", "tabularx",
    "algorithmic", "algorithm", "algorithm2e", "thebibliography", "verbatim", "lstlisting",
)
ABBREV = (
    "Fig.", "Figs.", "Eq.", "Eqs.", "Sec.", "Secs.", "Tab.", "Tabs.", "e.g.", "i.e.",
    "et al.", "vs.", "cf.", "etc.", "approx.", "resp.", "No.", "Ref.", "Refs.",
)
# 长单位排在短单位前（防止 14.2 ms 被截为 14.2m），兼容 LaTeX ~ 与 \%
NUM_TOKEN_RE = re.compile(
    r"(?<![A-Za-z])[-+]?\d+(?:\.\d+)?(?:[\s~]*(?:\\%|%|ms|mm|cm|km|px|rad|deg|kHz|Hz|dB|m|s|°)(?![A-Za-z]))?"
)
UNRESOLVED_PREFIXES = ("AUTHOR", "VERIFY", "GAP", "TODO")


@dataclass
class Mark:
    cmd: str
    start: int
    open_arg: int
    close_arg: int
    opt: str
    text: str
    line: int
    section: str
    claim_id: str = ""
    evidence: str = ""
    numbers: list[str] = field(default_factory=list)
    flags: list[str] = field(default_factory=list)
    inherited: bool = False

    @property
    def missing(self) -> bool:
        if self.inherited:
            return False
        return not self.evidence or self.evidence.upper().startswith(UNRESOLVED_PREFIXES)

    @property
    def undecided(self) -> bool:
        return self.evidence.endswith("?")


def mask_comments(text: str) -> str:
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


def match_brace(s: str, i: int) -> int:
    depth, k, n = 0, i, len(s)
    while k < n:
        if s[k] == "\\":
            k += 2
            continue
        if s[k] == "{":
            depth += 1
        elif s[k] == "}":
            depth -= 1
            if depth == 0:
                return k
        k += 1
    return -1


def match_bracket(s: str, i: int) -> int:
    b_depth, c_depth, k, n = 1, 0, i + 1, len(s)
    while k < n:
        if s[k] == "\\":
            k += 2
            continue
        if s[k] == "{":
            c_depth += 1
        elif s[k] == "}":
            c_depth = max(0, c_depth - 1)
        elif s[k] == "[" and c_depth == 0:
            b_depth += 1
        elif s[k] == "]" and c_depth == 0:
            b_depth -= 1
            if b_depth == 0:
                return k
        k += 1
    return -1


class Lines:
    def __init__(self, text: str):
        self.nl = [i for i, c in enumerate(text) if c == "\n"]

    def of(self, pos: int) -> int:
        return bisect.bisect_left(self.nl, pos) + 1


def extract_numbers(text: str) -> list[str]:
    cleaned = re.sub(r"\\(?:(?:no)?(?:up)?cite[a-zA-Z]*|ref|eqref|autoref|cref|Cref)\*?(?:\[[^\]]*\])*\{[^{}]*\}", " ", text)
    cleaned = re.sub(r"\[[^\]]*@[A-Za-z0-9_:\-\.]+[^\]]*\]|\[\s*\d+(?:\s*[,，\-–]\s*\d+)*\s*\]", " ", cleaned)
    cleaned = re.sub(r"\b(?:Table|Tab\.?|Figure|Fig\.?|Eq\.?|Sec\.?|Section|Algorithm|Alg\.?|Seq\.?|Sequence)\s*~?\s*[\dIVX\.\-a-zA-Z]+", " ", cleaned, flags=re.I)
    tokens = []
    for m in NUM_TOKEN_RE.finditer(cleaned):
        tok = re.sub(r"[\s~]+", "", m.group(0)).replace("\\%", "%")
        tokens.append(tok)
    return tokens


def section_index(masked: str, kind: str) -> list:
    entries = []
    if kind == "tex":
        for m in re.finditer(r"\\section\*?\s*\{([^}]*)\}", masked):
            entries.append((m.start(), m.group(1).strip()))
        for m in re.finditer(r"\\begin\{abstract\}", masked):
            entries.append((m.start(), "Abstract"))
        for m in re.finditer(r"\\end\{abstract\}", masked):
            entries.append((m.end(), "(front)"))
    else:
        for m in re.finditer(r"(?m)^#{1,2}\s+(.*)$", masked):
            entries.append((m.start(), m.group(1).strip()))
    entries.sort()
    return entries


def section_at(entries: list, pos: int) -> str:
    keys = [e[0] for e in entries]
    i = bisect.bisect_right(keys, pos) - 1
    return entries[i][1] if i >= 0 else "(front)"


def body_bounds(masked: str, kind: str) -> tuple[int, int]:
    if kind != "tex":
        return 0, len(masked)
    start = masked.find("\\begin{document}")
    start = 0 if start == -1 else start
    end = len(masked)
    for pat in ("\\bibliography{", "\\begin{thebibliography}", "\\end{document}"):
        k = masked.find(pat, start)
        if k != -1:
            end = min(end, k)
    return start, end


def words_of(rx: re.Pattern, text: str) -> list[str]:
    seen = []
    for m in rx.finditer(text):
        w = m.group(0).lower()
        if w not in seen:
            seen.append(w)
    return seen


def flags_for(mk: Mark) -> list[str]:
    out = []
    if mk.missing:
        out.append("缺证据/待校准")
    if mk.undecided:
        out.append("强度待定")
    hedges = words_of(HEDGE_RE, mk.text)
    if mk.cmd == "clm" and hedges:
        label = "情态词（证据是图表）" if FIGTAB_RE.search(mk.evidence) else "情态词"
        out.append(f"{label}: {', '.join(hedges)}")
    if mk.cmd == "why" and len(hedges) >= 2:
        out.append(f"推断标记叠加: {', '.join(hedges)}")
    boosters = words_of(BOOSTER_RE, mk.text)
    if boosters:
        out.append(f"程度副词: {', '.join(boosters)}")
    absolutes = words_of(ABSOLUTE_RE, mk.text)
    if absolutes:
        out.append(f"强断言: {', '.join(absolutes)}")
    return out


def find_marks(masked: str, kind: str, lines: Lines, sections: list) -> tuple[list[Mark], list[tuple[int, str]]]:
    marks: list[Mark] = []
    problems: list[tuple[int, str]] = []
    start, _ = body_bounds(masked, kind)
    n = len(masked)
    for m in MARK_RE.finditer(masked, start):
        cmd, j = m.group(1), m.end()
        line = lines.of(m.start())
        while j < n and masked[j] in " \t\r\n":
            j += 1
        opt = ""
        if j < n and masked[j] == "[":
            e = match_bracket(masked, j)
            if e == -1:
                problems.append((line, f"\\{cmd} 的方括号没有闭合"))
                continue
            opt = masked[j + 1:e]
            j = e + 1
            while j < n and masked[j] in " \t\r\n":
                j += 1
        if j >= n or masked[j] != "{":
            problems.append((line, f"\\{cmd} 后面缺少 {{…}}"))
            continue
        e = match_brace(masked, j)
        if e == -1:
            problems.append((line, f"\\{cmd} 的花括号没有闭合"))
            continue
        mk = Mark(cmd, m.start(), j, e, opt.strip(), masked[j + 1:e], line, section_at(sections, m.start()))
        idm = ID_RE.match(mk.opt)
        if idm:
            mk.claim_id, mk.evidence = idm.group(1), (idm.group(2) or "").strip()
        else:
            mk.evidence = mk.opt
        mk.numbers = extract_numbers(mk.text)
        if kind == "tex" and re.search(r"[^\x00-\x7f]", mk.opt):
            problems.append((line, f"\\{cmd} 方括号内含非 ASCII 字符，pdflatex 编译可能报错"))
        marks.append(mk)

    with_evidence = {
        m.claim_id for m in marks
        if m.claim_id and m.evidence and not m.evidence.upper().startswith(UNRESOLVED_PREFIXES)
    }
    for mk in marks:
        if mk.claim_id and not mk.evidence and mk.claim_id in with_evidence:
            mk.inherited = True
            mk.evidence = f"(见 {mk.claim_id})"
        mk.flags = flags_for(mk)
    return marks, problems


def check_cross_section_numbers(marks: list[Mark]) -> list[tuple[str, list[Mark]]]:
    by_id: dict[str, list[Mark]] = {}
    for mk in marks:
        if mk.claim_id and mk.cmd == "clm":
            by_id.setdefault(mk.claim_id, []).append(mk)
    mismatches = []
    for cid, grp in sorted(by_id.items()):
        if len(grp) < 2:
            continue
        num_sets = [tuple(g.numbers) for g in grp if g.numbers]
        if len(set(num_sets)) > 1:
            mismatches.append((cid, grp))
    return mismatches


def unmarked_candidates(masked: str, kind: str, marks: list[Mark], lines: Lines, sections: list) -> list:
    start, end = body_bounds(masked, kind)
    buf = list(masked)
    for mk in marks:
        for k in range(mk.start, mk.close_arg + 1):
            if buf[k] != "\n":
                buf[k] = " "
    s = "".join(buf)
    if kind == "tex":
        for env in MASK_ENVS:
            e = re.escape(env)
            s = re.sub(
                r"\\begin\{" + e + r"\}.*?\\end\{" + e + r"\}",
                lambda m: "".join("\n" if c == "\n" else " " for c in m.group(0)),
                s,
                flags=re.S,
            )
    else:
        s = re.sub(
            r"```.*?```|\$\$.*?\$\$|(?m)^[ \t]*\|.*\|[ \t]*$",
            lambda m: "".join("\n" if c == "\n" else " " for c in m.group(0)),
            s,
            flags=re.S,
        )
    for a in ABBREV:
        s = s.replace(a, a[:-1] + "\x00")
    s = re.sub(r"(?<=\d)\.(?=\d)", "\x00", s)
    out = []
    for m in re.finditer(r"[^.!?\n][^.!?]*?[.!?]", s[start:end]):
        raw_sent = m.group(0).replace("\x00", ".")
        pos = start + m.start() + (len(raw_sent) - len(raw_sent.lstrip()))
        sec = section_at(sections, pos)
        if not RESULT_SECTIONS.search(sec):
            continue
        clean = re.sub(r"\\[a-zA-Z@]+\*?(?:\[[^\]]*\])?", " ", raw_sent)
        clean = re.sub(r"\$[^$]*\$|[{}~]", " ", clean)
        clean = re.sub(r"\s+", " ", clean).strip()
        if len(clean.split()) < 6:
            continue
        reasons = []
        sh = STACKED_RE.search(clean)
        if sh:
            reasons.append(f"叠加/矛盾强度: {sh.group(0).lower()}")
        st_w = words_of(STRONG_RE, clean)
        if st_w:
            reasons.append(f"强主张词: {', '.join(st_w[:3])}")
        it_w = words_of(INTERP_RE, clean)
        if it_w:
            reasons.append(f"解释词: {', '.join(it_w[:2])}")
        if reasons:
            out.append((lines.of(pos), sec, "；".join(reasons), clean))
    return out


def strip_marks(raw: str, marks: list[Mark]) -> str:
    raw_cuts = []
    for mk in marks:
        raw_cuts.append((mk.start, mk.open_arg + 1))
        raw_cuts.append((mk.close_arg, mk.close_arg + 1))
    raw_cuts.sort()
    cuts: list[tuple[int, int]] = []
    for a, b in raw_cuts:
        if cuts and a <= cuts[-1][1]:
            cuts[-1] = (cuts[-1][0], max(cuts[-1][1], b))
        else:
            cuts.append((a, b))
    out, pos = [], 0
    for a, b in cuts:
        out.append(raw[pos:a])
        pos = b
    out.append(raw[pos:])
    s = "".join(out)
    return re.sub(r"(?m)^[ \t]*\\input\{[^}]*claimmarks(?:\.tex)?\}[ \t]*(?:%[^\n]*)?\r?\n", "", s)


def cell(s: str, limit: int = 0) -> str:
    s = re.sub(r"\s+", " ", s).strip().replace("|", r"\|")
    return (s[:limit - 1] + "…") if limit and len(s) > limit else s


def write_sheet(path: Path, src: Path, marks: list[Mark], cands: list, problems: list, mismatches: list) -> None:
    claims = [m for m in marks if m.cmd == "clm"]
    whys = [m for m in marks if m.cmd == "why"]
    L = [
        f"# 主张与机理解释核对表：{src.name}", "",
        f"主张 **{len(claims)}** 条，解释 **{len(whys)}** 条；"
        f"缺证据/待校准 **{sum(m.missing for m in marks)}** 条，"
        f"强度待定（`?`）**{sum(m.undecided for m in marks)}** 条。", "",
    ]
    if problems:
        L += ["## 标记语法问题", ""] + [f"- 第 {ln} 行：{msg}" for ln, msg in problems] + [""]
    if mismatches:
        L += ["## [高优预警] 跨节同编号数字不一致", ""]
        for cid, grp in mismatches:
            L += [f"### `{cid}`", "", "| 行 | 章节 | 提取数字 | 句子 |", "|---:|---|---|---|"]
            for g in grp:
                L.append(f"| {g.line} | {cell(g.section, 26)} | `{', '.join(g.numbers)}` | {cell(g.text)} |")
            L.append("")

    first = [m for m in marks if m.missing or m.undecided or m.cmd == "why"]
    L += ["## 先看这些（缺证据/待校准、强度待定、全部原因解释）", ""]
    if first:
        L += ["| 行 | 类型 | 编号 | 章节 | 证据 | 提示 | 句子 |", "|---:|---|---|---|---|---|---|"]
        for m in first:
            L.append(f"| {m.line} | {KIND[m.cmd]} | {cell(m.claim_id)} | {cell(m.section, 24)} "
                     f"| {cell(m.evidence)} | {cell('；'.join(m.flags))} | {cell(m.text)} |")
    else:
        L.append("无。")
    L.append("")

    ids = sorted({m.claim_id for m in marks if m.claim_id}, key=lambda x: (len(x), x))
    if ids:
        L += ["## 按编号对照（核对摘要、引言、实验、结论各处强度与数字是否一致）", ""]
        for cid in ids:
            L += [f"### {cid}", "", "| 行 | 章节 | 证据 | 提示 | 句子 |", "|---:|---|---|---|---|"]
            for m in [x for x in marks if x.claim_id == cid]:
                L.append(f"| {m.line} | {cell(m.section, 24)} | {cell(m.evidence)} "
                         f"| {cell('；'.join(m.flags))} | {cell(m.text)} |")
            L.append("")

    L += ["## 全部标记（按出现顺序）", ""]
    if marks:
        L += ["| # | 行 | 类型 | 编号 | 章节 | 证据 | 提示 | 句子 |", "|---:|---:|---|---|---|---|---|---|"]
        for i, m in enumerate(marks, 1):
            L.append(f"| {i} | {m.line} | {KIND[m.cmd]} | {cell(m.claim_id)} | {cell(m.section, 24)} "
                     f"| {cell(m.evidence)} | {cell('；'.join(m.flags))} | {cell(m.text)} |")
    else:
        L.append("没有找到 `\\clm` 或 `\\why` 标记。")
    L.append("")

    L += [f"## 可能漏标的句子（共 {len(cands)} 句）", ""]
    if cands:
        L += ["| 行 | 章节 | 命中原因 | 句子 |", "|---:|---|---|---|"]
        for ln, sec, why, sent in cands[:40]:
            L.append(f"| {ln} | {cell(sec, 24)} | {cell(why)} | {cell(sent, 160)} |")
    else:
        L.append("无。")
    L.append("")
    path.write_text("\n".join(L), encoding="utf-8")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", type=Path, help="带标记的稿件（.tex/.md/.txt）")
    ap.add_argument("--sheet", type=Path, help="把主张表写进这个 Markdown 文件")
    ap.add_argument("--check-numbers", action="store_true", help="检查同一编号在摘要/引言/实验/结论各处的数字是否漂移")
    ap.add_argument("--strip", type=Path, help="去掉所有标记，写出干净文件")
    args = ap.parse_args()

    raw = args.file.read_text(encoding="utf-8", errors="replace")
    kind = "tex" if args.file.suffix.lower() == ".tex" else "md"
    masked = mask_comments(raw) if kind == "tex" else raw
    lines = Lines(raw)
    sections = section_index(masked, kind)
    marks, problems = find_marks(masked, kind, lines, sections)

    if args.strip:
        if args.strip.resolve() == args.file.resolve():
            print("--strip 的输出文件不能和输入是同一个文件", file=sys.stderr)
            return 2
        if problems:
            for ln, msg in problems:
                print(f"第 {ln} 行：{msg}", file=sys.stderr)
            return 1
        args.strip.write_text(strip_marks(raw, marks), encoding="utf-8")
        print(f"已去掉 {len(marks)} 处标记 -> {args.strip}")
        return 0

    cands = unmarked_candidates(masked, kind, marks, lines, sections)
    mismatches = check_cross_section_numbers(marks) if args.check_numbers else []
    claims = [m for m in marks if m.cmd == "clm"]
    whys = [m for m in marks if m.cmd == "why"]
    print(f"文件：{args.file}")
    print(f"  主张 {len(claims)} 条，解释 {len(whys)} 条")
    print(f"  缺证据/待校准 {sum(m.missing for m in marks)} 条，强度待定 {sum(m.undecided for m in marks)} 条")
    if args.check_numbers:
        print(f"  跨节同编号数字不一致预警：{len(mismatches)} 组")
        for cid, grp in mismatches:
            print(f"    [!] `{cid}` 数字不一致：" + " vs ".join(f"{g.section}({','.join(g.numbers)})" for g in grp))
    print(f"  可能漏标 {len(cands)} 句")
    for ln, msg in problems:
        print(f"  [!] 第 {ln} 行：{msg}")
    if args.sheet:
        write_sheet(args.sheet, args.file, marks, cands, problems, mismatches)
        print(f"  主张表已写入 {args.sheet}")
    return 1 if (problems or mismatches) else 0


if __name__ == "__main__":
    sys.exit(main())
