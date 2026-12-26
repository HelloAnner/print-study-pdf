#!/usr/bin/env python3
r"""
Static quality-gate linter for `print-study-pdf` monographs (.tex + figures/*.svg).

Enforces deterministic editorial & visual rules before/during PDF compilation so
quality and stability do not depend solely on LLM memory:
  1. Output PDF filename carries an immutable `YYYY-MM-DD ` creation-date prefix.
  2. Document title (\studytitle) and section/subsection headings stay concise
     and scannable (no colon-stuffed multi-item chains, no ticket IDs / clickbait).
  3. Opening `leadbox` stays short (<= 175 CJK-equiv chars), multi-paragraph
     (no single giant blob), and never a semicolon-stuffed chapter syllabus.
  4. Body paragraphs stay breathable (anti-wall-of-text: warns > 175 CJK-equiv
     chars / > 110 EN words; fails > 220 CJK-equiv chars / > 140 EN words) while
     guarding against AI-flavor bold-colon bullet-list overuse.
  5. Chinese prose passes deterministic AI-flavor checks (no clichés, no 3/4-char
     slogan + parenthetical bullet shells like `定规矩（...）：`, no cheap
     `大脑/工具间` metaphors, no coaching preambles, no excessive `不是…而是…`).
  6. Safe LaTeX structure (never wrap breakable `codeblock` inside `minipage`).
  7. Warm-Stone SVG craft: valid XML, explicit viewBox, `#E8E6DC` rounded mat,
     zero `feDropShadow`, zero `FIG XX` eyebrows, zero multi-line top header
     stacks, readable font sizes (>= 9.2px), restrained palette (no legacy blood-red
     `#b83333` or bright purple `#6d4dc7`), and text-wall density guard.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from dataclasses import asdict, dataclass
from pathlib import Path


WARM_MAT_HEX = {"#e8e6dc", "#e8e5dc", "#eae7df", "#ebe8df"}
BANNED_LEGACY_HEX = {
    "#b83333": "loud blood-red pill (#B83333) — use soft clay tint #F7EDE8 + #A84233 text instead",
    "#6d4dc7": "high-saturation purple (#6D4DC7) — stick to <= 2 organic Anthropic accents",
}

AI_CLICHES = [
    "综上所述",
    "总而言之",
    "值得注意的是",
    "不仅如此",
    "此外，需要强调的是",
    "显而易见",
    "从本质上讲",
    "犹如一把双刃剑",
    "让我们深入探讨",
    "不可或缺",
    "赋能",
    "抓手",
    "全面提升",
    "显著优化",
    "核心引擎",
]

COACHING_PATTERNS = [
    r"在正式展开(?:技术细节|之前)",
    r"先用最直白的话说明",
    r"本文将带你(?:深入)?了解",
    r"接下来我们将从.{1,10}维度",
    r"全篇自顶向下依次回答",
    r"本文系统定义.{0,40}依次回答",
]

CHEAP_METAPHOR_PATTERNS = [
    r"把.{1,12}比作[「“\"]?(?:大脑|手脚|工具间|桥梁|守门员|总控台)",
    r"如果把.{1,16}(?:看作|比作)[「“\"]?(?:大脑|手脚|工具间)",
]

HEADING_CLICKBAIT = [
    "血坑",
    "当头棒喝",
    "硬核",
    "全景深潜",
    "终极指南",
    "一文看懂",
]


@dataclass
class Issue:
    severity: str  # "ERROR" | "WARN"
    code: str
    file: str
    message: str


def _strip_tex_commands(text: str) -> str:
    """Strip common inline LaTeX markup to measure visible character length."""
    # Remove LaTeX comments
    text = re.sub(r"(?<!\\)%.*$", "", text, flags=re.MULTILINE)
    # Replace \codeinline{x}, \textbf{x}, \texttt{x}, \keyterm{x} -> x
    for _ in range(3):
        text = re.sub(
            r"\\(?:textbf|textit|texttt|emph|codeinline|keyterm|small|footnotesize)\{([^{}]*)\}",
            r"\1",
            text,
        )
    text = re.sub(r"\\(?:,|enspace|quad|label\{[^{}]*\}|ref\{[^{}]*\})", " ", text)
    text = re.sub(r"\\[a-zA-Z]+\*?", "", text)
    text = text.replace("{", "").replace("}", "")
    text = re.sub(r"\s+", " ", text).strip()
    return text


def _cjk_equiv_len(text: str) -> int:
    """Estimate Chinese-equivalent visual length (1 CJK = 1, 2 ASCII chars = 1)."""
    cjk = len(re.findall(r"[\u4e00-\u9fff\u3000-\u303f\uff00-\uffef]", text))
    ascii_chars = len(re.findall(r"[A-Za-z0-9_./:-]", text))
    return cjk + (ascii_chars + 1) // 2


def _extract_braced(tex: str, macro: str) -> list[tuple[int, str]]:
    """Extract all occurrences of \\macro{...} with balanced braces and 1-based line numbers."""
    results: list[tuple[int, str]] = []
    pattern = re.compile(rf"\\{macro}\*?\{{")
    for m in pattern.finditer(tex):
        start = m.end()
        depth = 1
        i = start
        while i < len(tex) and depth > 0:
            if tex[i] == "\\" and i + 1 < len(tex):
                i += 2
                continue
            if tex[i] == "{":
                depth += 1
            elif tex[i] == "}":
                depth -= 1
            i += 1
        if depth == 0:
            line_no = tex.count("\n", 0, m.start()) + 1
            results.append((line_no, tex[start : i - 1]))
    return results


def _strip_code_and_tables(tex: str) -> str:
    """Remove codeblock, lstlisting, and comments before prose AI-flavor scanning."""
    cleaned = re.sub(r"(?<!\\)%.*$", "", tex, flags=re.MULTILINE)
    cleaned = re.sub(
        r"\\begin\{(?:codeblock|lstlisting)\}.*?\\end\{(?:codeblock|lstlisting)\}",
        "",
        cleaned,
        flags=re.DOTALL,
    )
    return cleaned


def _blank_out_span(text: str, pattern: str) -> str:
    """Replace matched spans with equal number of newlines so line numbers stay exact."""
    return re.sub(
        pattern,
        lambda m: "\n" * m.group(0).count("\n"),
        text,
        flags=re.DOTALL,
    )


def _iter_body_paragraphs(raw_tex: str) -> list[tuple[int, str]]:
    """Extract body prose paragraphs (1-based start line, raw paragraph text) outside tables/lists/code/leadbox."""
    doc_m = re.search(r"\\begin\{document\}(.*?)(?:\\end\{document\}|\Z)", raw_tex, flags=re.DOTALL)
    if not doc_m:
        return []
    base_line = raw_tex.count("\n", 0, doc_m.start(1)) + 1
    body = doc_m.group(1)
    # Strip comments while preserving newlines
    body = re.sub(r"(?<!\\)%[^\n]*", "", body)
    # Blank out non-prose environments while preserving line counts
    for env in (
        "leadbox",
        "codeblock",
        "lstlisting",
        "verbatim",
        "studytable",
        "table",
        "table\\*",
        "tabular",
        "tabularx",
        "itemize",
        "enumerate",
        "description",
        "figure",
        "figure\\*",
        "equation",
        "equation\\*",
        "align",
        "align\\*",
        "gather",
        "gather\\*",
        "metricgrid",
        "comparegrid",
        "steplist",
    ):
        body = _blank_out_span(body, rf"\\begin\{{{env}\}}.*?\\end\{{{env}\}}")

    # Blank out multi-line \studyfigure[...]{...}{...} and \section/\subsection/\subsubsection blocks
    def _blank_macro_calls(src: str, macro_name: str, arg_count: int) -> str:
        out = list(src)
        pat = re.compile(rf"\\{macro_name}\*?")
        for m in pat.finditer(src):
            i = m.end()
            # Optional [...] arguments
            while i < len(src):
                while i < len(src) and src[i] in " \t\n":
                    i += 1
                if i < len(src) and src[i] == "[":
                    depth = 1
                    i += 1
                    while i < len(src) and depth > 0:
                        if src[i] == "\\" and i + 1 < len(src):
                            i += 2
                            continue
                        if src[i] == "[":
                            depth += 1
                        elif src[i] == "]":
                            depth -= 1
                        i += 1
                else:
                    break
            matched_args = 0
            while matched_args < arg_count and i < len(src):
                while i < len(src) and src[i] in " \t\n":
                    i += 1
                if i < len(src) and src[i] == "{":
                    depth = 1
                    i += 1
                    while i < len(src) and depth > 0:
                        if src[i] == "\\" and i + 1 < len(src):
                            i += 2
                            continue
                        if src[i] == "{":
                            depth += 1
                        elif src[i] == "}":
                            depth -= 1
                        i += 1
                    matched_args += 1
                else:
                    break
            if matched_args == arg_count:
                for k in range(m.start(), i):
                    if out[k] != "\n":
                        out[k] = " "
        return "".join(out)

    body = _blank_macro_calls(body, "studyfigure", 2)
    for heading_macro in ("section", "subsection", "subsubsection", "caption"):
        body = _blank_macro_calls(body, heading_macro, 1)

    paragraphs: list[tuple[int, str]] = []
    pos = 0
    for chunk in re.split(r"(\n[ \t]*\n+)", body):
        if not chunk:
            continue
        if re.fullmatch(r"\n[ \t]*\n+", chunk):
            pos += len(chunk)
            continue
        stripped = chunk.strip()
        if stripped:
            # Skip pure layout/control directive chunks
            non_ctrl = re.sub(
                r"\\(?:makestudyheader|newpage|clearpage|tableofcontents|medskip|smallskip|bigskip|noindent|vspace\{[^{}]*\}|hspace\{[^{}]*\}|label\{[^{}]*\}|begin\{[^{}]*\}|end\{[^{}]*\})",
                "",
                stripped,
            ).strip()
            if non_ctrl:
                lead_ws = len(chunk) - len(chunk.lstrip("\n"))
                line_no = base_line + body.count("\n", 0, pos + lead_ws)
                paragraphs.append((line_no, stripped))
        pos += len(chunk)
    return paragraphs


def _lint_body_pacing_and_lists(raw_tex: str, fname: str) -> list[Issue]:
    """Enforce breathable paragraphs (anti-wall-of-text) while preventing AI bullet-list overuse."""
    issues: list[Issue] = []

    # A. Body paragraph length check
    for line_no, para_raw in _iter_body_paragraphs(raw_tex):
        vis = _strip_tex_commands(para_raw)
        if not vis:
            continue
        cjk_chars = len(re.findall(r"[\u4e00-\u9fff]", vis))
        cjk_equiv = _cjk_equiv_len(vis)
        words = len(re.findall(r"[A-Za-z0-9_'-]+", vis))
        preview = vis[:36] + ("..." if len(vis) > 36 else "")

        if cjk_chars >= 12:
            # Chinese / mixed prose (154mm measure ~38-40 CJK chars/line)
            if cjk_equiv > 220:
                est_lines = round(cjk_equiv / 38.0, 1)
                issues.append(
                    Issue(
                        "ERROR",
                        "PARAGRAPH_TOO_LONG",
                        f"{fname}:{line_no}",
                        f"Body paragraph is a dense wall of text ({cjk_equiv} CJK-equiv chars, ~{est_lines} lines > 220): "
                        f"`{preview}`. Split at a natural logical beat into 2-4 sentence paragraphs (~70-150 chars, 2.5-4.5 lines) "
                        "without turning prose into an AI bullet list.",
                    )
                )
            elif cjk_equiv > 175:
                est_lines = round(cjk_equiv / 38.0, 1)
                issues.append(
                    Issue(
                        "WARN",
                        "PARAGRAPH_LONG",
                        f"{fname}:{line_no}",
                        f"Body paragraph is slightly long ({cjk_equiv} CJK-equiv chars, ~{est_lines} lines; target 70-150): `{preview}`.",
                    )
                )
        elif words >= 25:
            # Pure English prose
            if words > 140:
                issues.append(
                    Issue(
                        "ERROR",
                        "PARAGRAPH_TOO_LONG",
                        f"{fname}:{line_no}",
                        f"English body paragraph is a dense wall of text ({words} words > 140): `{preview}`. "
                        "Split into concise 2-4 sentence paragraphs (~45-95 words).",
                    )
                )
            elif words > 110:
                issues.append(
                    Issue(
                        "WARN",
                        "PARAGRAPH_LONG",
                        f"{fname}:{line_no}",
                        f"English body paragraph is slightly long ({words} words; target 45-95): `{preview}`.",
                    )
                )

    # B. Guard against AI-flavor bullet-list spam & bloated bullet items
    doc_m = re.search(r"\\begin\{document\}(.*?)(?:\\end\{document\}|\Z)", raw_tex, flags=re.DOTALL)
    if doc_m:
        body = re.sub(r"(?<!\\)%[^\n]*", "", doc_m.group(1))
        base_line = raw_tex.count("\n", 0, doc_m.start(1)) + 1
        total_bold_lead_items = 0
        for lm in re.finditer(r"\\begin\{(?:itemize|enumerate)\}(.*?)\\end\{(?:itemize|enumerate)\}", body, flags=re.DOTALL):
            list_text = lm.group(1)
            list_line = base_line + body.count("\n", 0, lm.start())
            items = re.split(r"(?=\\item\b)", list_text)
            bold_in_list = 0
            for it in items:
                if not it.lstrip().startswith(r"\item"):
                    continue
                if re.match(r"\\item\s*(?:\[[^\]]*\])?\s*\\textbf\{", it.lstrip()):
                    bold_in_list += 1
                    total_bold_lead_items += 1
                vis_it = _strip_tex_commands(re.sub(r"^\\item\s*(?:\[[^\]]*\])?", "", it.strip()))
                cjk_it = len(re.findall(r"[\u4e00-\u9fff]", vis_it))
                eq_it = _cjk_equiv_len(vis_it)
                words_it = len(re.findall(r"[A-Za-z0-9_'-]+", vis_it))
                if (cjk_it >= 10 and eq_it > 165) or (cjk_it < 10 and words_it > 105):
                    issues.append(
                        Issue(
                            "WARN",
                            "BULLET_TOO_LONG",
                            f"{fname}:{list_line}",
                            f"Bullet item is too dense ({eq_it} CJK-equiv / {words_it} words). "
                            "Tighten to 1-2 crisp sentences or rewrite as short flowing paragraphs.",
                        )
                    )
            if bold_in_list >= 6:
                issues.append(
                    Issue(
                        "WARN",
                        "AI_BULLET_LIST_HEAVY",
                        f"{fname}:{list_line}",
                        f"Single list has {bold_in_list} bold-lead bullets (AI checklist feel). "
                        "Keep lists compact (3-5 discrete items) and move causal prose into short paragraphs.",
                    )
                )
        if total_bold_lead_items >= 12:
            issues.append(
                Issue(
                    "WARN",
                    "AI_BULLET_LIST_HEAVY",
                    fname,
                    f"Document uses {total_bold_lead_items} bold-lead bullet items overall; "
                    "replace routine checklist bullets with crisp 2-4 sentence paragraphs.",
                )
            )

    return issues


def lint_tex(tex_path: Path, output_pdf: Path | None = None) -> list[Issue]:
    issues: list[Issue] = []
    fname = tex_path.name
    raw = tex_path.read_text(encoding="utf-8")
    prose = _strip_code_and_tables(raw)

    # 1. Output PDF filename creation-date prefix check (YYYY-MM-DD )
    if output_pdf is not None:
        pdf_name = output_pdf.name
        if not re.match(r"^\d{4}-\d{2}-\d{2}[\s_-]+.+\.pdf$", pdf_name):
            issues.append(
                Issue(
                    "ERROR",
                    "PDF_DATE_PREFIX",
                    pdf_name,
                    "Output PDF filename must start with immutable creation-date prefix "
                    "`YYYY-MM-DD ` (e.g., `2026-12-23 简洁标题.pdf`).",
                )
            )
        if re.search(r"(?i)(?:\s|_|-)v[2-9]\.pdf$", pdf_name):
            issues.append(
                Issue(
                    "WARN",
                    "PDF_VERSION_SUFFIX",
                    pdf_name,
                    "Avoid `v2`/`v3` suffixes in output PDF filename; overwrite cleanly using the original title.",
                )
            )

    # 2. Main title length (\studytitle)
    for line_no, val in _extract_braced(prose, "studytitle"):
        vis = _strip_tex_commands(val)
        n = _cjk_equiv_len(vis)
        if n > 24:
            issues.append(
                Issue(
                    "ERROR",
                    "TITLE_TOO_LONG",
                    f"{fname}:{line_no}",
                    f"\\studytitle is too long ({n} CJK-equiv chars > 24): `{vis}`. "
                    "Keep main title to 10-18 chars and move scope/details into \\studysubtitle.",
                )
            )
        elif n > 20:
            issues.append(
                Issue(
                    "WARN",
                    "TITLE_LONG",
                    f"{fname}:{line_no}",
                    f"\\studytitle is slightly long ({n} CJK-equiv chars; target 10-18): `{vis}`.",
                )
            )

    # 3. Section & subsection heading conciseness
    for level, max_err, max_warn in (("section", 16, 13), ("subsection", 18, 15)):
        for line_no, val in _extract_braced(prose, level):
            vis = _strip_tex_commands(val)
            n = _cjk_equiv_len(vis)
            if n > max_err:
                issues.append(
                    Issue(
                        "ERROR",
                        "HEADING_TOO_LONG",
                        f"{fname}:{line_no}",
                        f"\\{level} exceeds length budget ({n} > {max_err} CJK-equiv): `{vis}`. "
                        "Keep headings crisp (4-12 chars) for clean Zotero TOC scanning.",
                    )
                )
            elif n > max_warn:
                issues.append(
                    Issue(
                        "WARN",
                        "HEADING_LONG",
                        f"{fname}:{line_no}",
                        f"\\{level} is slightly verbose ({n} CJK-equiv; target 4-12): `{vis}`.",
                    )
                )
            if ("：" in vis or ":" in vis) and ("、" in vis or "与" in vis):
                issues.append(
                    Issue(
                        "ERROR",
                        "HEADING_COLON_CHAIN",
                        f"{fname}:{line_no}",
                        f"\\{level} uses colon-stuffed multi-item chain: `{vis}`. Use one crisp single-topic phrase.",
                    )
                )
            if re.search(r"\b[fg]-\d{6,}\b|\b\d{4}-\d{2}-\d{2}\b|\b\d{2}/\d{2}\b", vis):
                issues.append(
                    Issue(
                        "WARN",
                        "HEADING_RAW_META",
                        f"{fname}:{line_no}",
                        f"\\{level} embeds raw date/ticket ID (`{vis}`); move dates/IDs into opening prose sentence.",
                    )
                )
            for word in HEADING_CLICKBAIT:
                if word in vis:
                    issues.append(
                        Issue(
                            "ERROR",
                            "HEADING_CLICKBAIT",
                            f"{fname}:{line_no}",
                            f"\\{level} contains melodramatic word `{word}`: `{vis}`.",
                        )
                    )

    # 4. Opening leadbox check (short, multi-paragraph, zero syllabus dump)
    lead_m = re.search(r"\\begin\{leadbox\}(.*?)\\end\{leadbox\}", prose, flags=re.DOTALL)
    if lead_m:
        lead_raw = lead_m.group(1).strip()
        lead_line = prose.count("\n", 0, lead_m.start()) + 1
        lead_vis = _strip_tex_commands(lead_raw)
        lead_len = _cjk_equiv_len(lead_vis)
        paras = [p.strip() for p in re.split(r"\n\s*\n", lead_raw) if p.strip()]
        semi_count = lead_vis.count("；") + lead_vis.count(";")

        if lead_len > 180:
            issues.append(
                Issue(
                    "ERROR",
                    "LEADBOX_TOO_LONG",
                    f"{fname}:{lead_line}",
                    f"leadbox is too long ({lead_len} CJK-equiv chars > 180). "
                    "Keep it to 70-130 chars split into 2-3 short crisp takeaway paragraphs.",
                )
            )
        elif lead_len > 140:
            issues.append(
                Issue(
                    "WARN",
                    "LEADBOX_LONG",
                    f"{fname}:{lead_line}",
                    f"leadbox is slightly long ({lead_len} CJK-equiv chars; target 70-130).",
                )
            )
        if len(paras) == 1 and lead_len > 95:
            issues.append(
                Issue(
                    "WARN",
                    "LEADBOX_SINGLE_WALL",
                    f"{fname}:{lead_line}",
                    f"leadbox is a single dense paragraph ({lead_len} chars). Split into 2-3 short paragraphs for easy scanning.",
                )
            )
        if semi_count >= 4 or re.search(r"依次回答|全篇.{0,12}(?:回答|介绍|拆解)|第\s*\d+[–-]\d+\s*章", lead_vis):
            issues.append(
                Issue(
                    "ERROR",
                    "LEADBOX_SYLLABUS",
                    f"{fname}:{lead_line}",
                    "leadbox reads like a chapter syllabus / semicolon list instead of crisp core conclusions & viewpoints.",
                )
            )

    # 5. Deterministic Chinese AI-flavor & slogan-bullet checks
    for cliché in AI_CLICHES:
        if cliché in prose:
            issues.append(
                Issue(
                    "ERROR",
                    "AI_CLICHE",
                    fname,
                    f"AI-flavor cliché detected in prose: `{cliché}`. Rewrite in direct engineering voice.",
                )
            )

    for pat in COACHING_PATTERNS:
        m = re.search(pat, prose)
        if m:
            line_no = prose.count("\n", 0, m.start()) + 1
            issues.append(
                Issue(
                    "ERROR",
                    "AI_COACHING_PREAMBLE",
                    f"{fname}:{line_no}",
                    f"Meta-coaching / warm-up filler detected (`{m.group(0)}`). Cut preamble and start directly with facts.",
                )
            )

    for pat in CHEAP_METAPHOR_PATTERNS:
        m = re.search(pat, prose)
        if m:
            line_no = prose.count("\n", 0, m.start()) + 1
            issues.append(
                Issue(
                    "ERROR",
                    "AI_CHEAP_METAPHOR",
                    f"{fname}:{line_no}",
                    f"Cheap anthropomorphic metaphor detected (`{m.group(0)}`). State the real architectural boundary directly.",
                )
            )

    # Detect 3/4-char slogan + parenthetical bullet template:
    # e.g. \item \textbf{定规矩（契约与 Schema）：} or \item \textbf{怎么接（第 1–4 章）：}
    slogan_bullets = re.findall(
        r"\\item\s+\\textbf\{[\u4e00-\u9fff]{2,4}\s*[（(][^）)\n]{2,18}[）)]\s*[：:]?",
        prose,
    )
    if len(slogan_bullets) >= 2:
        issues.append(
            Issue(
                "ERROR",
                "AI_SLOGAN_BULLETS",
                fname,
                f"Detected {len(slogan_bullets)} rhyming slogan + parenthetical bullets "
                f"(e.g., `{slogan_bullets[0]}`). Replace 3-char slogans with concrete engineering terms.",
            )
        )

    not_but_hits = re.findall(r"不是[^。！？\n]{2,30}而是", prose)
    if len(not_but_hits) >= 4:
        issues.append(
            Issue(
                "WARN",
                "AI_NOT_BUT_OVERUSE",
                fname,
                f"Found {len(not_but_hits)} `不是…而是…` constructions; cut rhetorical contrasts and state facts directly.",
            )
        )

    # 6. Body paragraph rhythm (anti-wall-of-text) & restrained list guard
    issues.extend(_lint_body_pacing_and_lists(raw, fname))

    # 7. Structural LaTeX safety: minipage wrapping breakable codeblock causes phantom split lines
    if re.search(r"\\begin\{minipage\}.*?\\begin\{codeblock\}", raw, flags=re.DOTALL):
        issues.append(
            Issue(
                "ERROR",
                "MINIPAGE_CODEBLOCK",
                fname,
                "Do not wrap breakable `codeblock` inside `minipage` (causes phantom split rules/gaps in tcolorbox).",
            )
        )

    return issues


def lint_svg(svg_path: Path) -> list[Issue]:
    issues: list[Issue] = []
    fname = svg_path.name

    try:
        tree = ET.parse(svg_path)
    except ET.ParseError as exc:
        return [Issue("ERROR", "SVG_INVALID_XML", fname, f"Invalid XML: {exc}")]

    root = tree.getroot()
    if not root.attrib.get("viewBox"):
        issues.append(Issue("ERROR", "SVG_NO_VIEWBOX", fname, "Missing explicit `viewBox` attribute."))

    # Check warm-stone outer mat in top rects
    rects = [el for el in root.iter() if el.tag.endswith("rect")]
    top_fills = {r.attrib.get("fill", "").strip().lower() for r in rects[:4]}
    if not (top_fills & WARM_MAT_HEX):
        issues.append(
            Issue(
                "WARN",
                "SVG_NO_WARM_MAT",
                fname,
                "Outer Warm-Stone mat (`#E8E6DC`) not detected in top-level rects.",
            )
        )
    elif rects:
        outer = rects[0]
        if outer.attrib.get("fill", "").strip().lower() in WARM_MAT_HEX and not outer.attrib.get("rx"):
            issues.append(
                Issue(
                    "WARN",
                    "SVG_SQUARE_MAT",
                    fname,
                    "Outer Warm-Stone mat lacks rounded corners (`rx=\"14\"`).",
                )
            )

    # Ban drop shadows
    if any(el.tag.endswith("feDropShadow") for el in root.iter()):
        issues.append(
            Issue(
                "ERROR",
                "SVG_DROP_SHADOW",
                fname,
                "`feDropShadow` detected; Warm-Stone editorial style requires flat mats with zero shadows.",
            )
        )

    # Check banned legacy colors
    all_colors: set[str] = set()
    for el in root.iter():
        for attr in ("fill", "stroke"):
            val = el.attrib.get(attr, "").strip().lower()
            if val.startswith("#"):
                all_colors.add(val)
    for bad_hex, reason in BANNED_LEGACY_HEX.items():
        if bad_hex in all_colors:
            issues.append(Issue("WARN", "SVG_LEGACY_COLOR", fname, f"Legacy color `{bad_hex}`: {reason}"))

    # Determine inner stage Y to detect redundant top header stack
    stage_y = 16.0
    for r in rects[1:4]:
        fill = r.attrib.get("fill", "").strip().lower()
        if fill in {"#fafaf8", "#faf9f5", "#ffffff"}:
            try:
                stage_y = float(r.attrib.get("y", "16"))
            except ValueError:
                pass
            break

    texts = [el for el in root.iter() if el.tag.endswith("text")]
    top_header_texts: list[str] = []
    tiny_fonts: list[tuple[float, str]] = []
    total_cjk_equiv = 0

    for t in texts:
        full_txt = "".join(t.itertext()).strip()
        if not full_txt:
            continue
        total_cjk_equiv += _cjk_equiv_len(full_txt)

        # Ban FIG 01 / FIG 04 / FIGURE 2 eyebrow inside SVG
        if re.search(r"(?i)\bFIG(?:URE)?\s*0?\d+\b", full_txt):
            issues.append(
                Issue(
                    "ERROR",
                    "SVG_REDUNDANT_FIG_LABEL",
                    fname,
                    f"Redundant `FIG XX` label inside SVG (`{full_txt[:60]}`). LaTeX already numbers figures below.",
                )
            )

        # Check top-mat stacked header lines (above inner stage)
        try:
            ty = float(t.attrib.get("y", "999"))
        except ValueError:
            ty = 999.0
        if stage_y > 24 and ty < stage_y:
            top_header_texts.append(full_txt)

        # Font size floor check
        fs_raw = t.attrib.get("font-size", "")
        if fs_raw:
            try:
                fs = float(re.sub(r"px$", "", fs_raw.strip()))
                if fs < 9.0:
                    tiny_fonts.append((fs, full_txt[:30]))
            except ValueError:
                pass

    if len(top_header_texts) >= 2:
        issues.append(
            Issue(
                "ERROR",
                "SVG_MULTI_LINE_TOP_HEADER",
                fname,
                f"Detected {len(top_header_texts)} stacked header text lines in top mat "
                f"(`{' | '.join(top_header_texts)[:90]}`). Use a headerless mat in PDFs or at most 1 short line (<=14 chars).",
            )
        )
    elif len(top_header_texts) == 1 and _cjk_equiv_len(top_header_texts[0]) > 20:
        issues.append(
            Issue(
                "WARN",
                "SVG_LONG_TOP_TITLE",
                fname,
                f"Top mat headline is verbose (`{top_header_texts[0]}`). Prefer headerless mat in PDFs or <= 14 CJK chars.",
            )
        )

    if tiny_fonts:
        sample = ", ".join(f"{sz:g}px `{txt}`" for sz, txt in tiny_fonts[:3])
        issues.append(
            Issue(
                "WARN",
                "SVG_TINY_FONT",
                fname,
                f"Detected {len(tiny_fonts)} text elements below 9.0px ({sample}); keep readable labels >= 10.2px.",
            )
        )

    # Text-in-boxes density heuristic (warn when an 820px figure packs paragraph-level text)
    if total_cjk_equiv > 460:
        issues.append(
            Issue(
                "WARN",
                "SVG_TEXT_HEAVY",
                fname,
                f"SVG contains ~{total_cjk_equiv} CJK-equiv chars across {len(texts)} text nodes. "
                "Verify with Squint/Blur Test that this is true visual-spatial encoding, not text-in-boxes.",
            )
        )

    return issues


def lint_project(tex_path: Path, output_pdf: Path | None = None) -> list[Issue]:
    issues = lint_tex(tex_path, output_pdf=output_pdf)
    search_dirs = [tex_path.parent]
    fig_dir = tex_path.parent / "figures"
    if fig_dir.is_dir():
        search_dirs.append(fig_dir)
    seen: set[Path] = set()
    for d in search_dirs:
        for svg in sorted(d.glob("*.svg")):
            rp = svg.resolve()
            if rp not in seen:
                seen.add(rp)
                issues.extend(lint_svg(svg))
    return issues


def main() -> None:
    parser = argparse.ArgumentParser(description="Static quality-gate linter for print-study-pdf monographs.")
    parser.add_argument("tex_file", help="Path to main .tex file")
    parser.add_argument("-o", "--output", help="Planned output PDF path (to validate YYYY-MM-DD prefix)")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero on any ERROR")
    parser.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON report")
    args = parser.parse_args()

    tex_path = Path(args.tex_file).expanduser().resolve()
    if not tex_path.is_file():
        print(f"[ERROR] File not found: {tex_path}", file=sys.stderr)
        sys.exit(1)

    out_pdf = Path(args.output).expanduser() if args.output else None
    issues = lint_project(tex_path, output_pdf=out_pdf)
    errors = [i for i in issues if i.severity == "ERROR"]
    warns = [i for i in issues if i.severity == "WARN"]

    if args.as_json:
        print(
            json.dumps(
                {
                    "ok": len(errors) == 0,
                    "errors": len(errors),
                    "warnings": len(warns),
                    "issues": [asdict(i) for i in issues],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
    else:
        print(f"[Quality Gate Lint] {tex_path.name}: {len(errors)} error(s), {len(warns)} warning(s)")
        for issue in issues:
            print(f"  [{issue.severity}] ({issue.code}) {issue.file}: {issue.message}")

    if args.strict and errors:
        sys.exit(2)


if __name__ == "__main__":
    main()
