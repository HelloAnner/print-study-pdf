# Typography & Component Reference (`print-study.sty`)

## 1. Cross-Platform Bilingual Font Architecture

`print-study.sty` uses layered `\IfFontExistsTF` fallbacks so the exact same `.tex` source compiles cleanly on macOS, Linux, and Windows (down to Tectonic/TeX Live built-in fonts if optional system fonts are missing):

| Slot | Latin / Math Fallback Chain | CJK Fallback Chain | Purpose |
| :--- | :--- | :--- | :--- |
| Main (Serif) | `Charter` $\to$ `Source Serif 4` $\to$ `Noto Serif` $\to$ `Georgia` $\to$ `Liberation Serif` $\to$ `TeX Gyre Termes` | `Noto Serif CJK SC` $\to$ `Source Han Serif SC` $\to$ `Songti SC` $\to$ `SimSun` $\to$ `FandolSong` | Body prose — crisp across screen, web viewers, and 600–1200 DPI print |
| Sans | `Helvetica Neue` $\to$ `Inter` $\to$ `Noto Sans` $\to$ `Liberation Sans` $\to$ `Arial` $\to$ `TeX Gyre Heros` | `Noto Sans CJK SC` $\to$ `Source Han Sans SC` $\to$ `STHeiti`/`Heiti SC Medium` $\to$ `Microsoft YaHei` $\to$ `WenQuanYi Micro Hei` $\to$ `FandolHei` | Headings, table headers, captions, callout titles |
| Monospace | `Maple Mono NF CN` $\to$ `JetBrains Mono` $\to$ `Fira Code` $\to$ `Cascadia Mono` $\to$ `DejaVu Sans Mono` $\to$ `Menlo` $\to$ `Latin Modern Mono` | `Maple Mono NF CN` $\to$ `Noto Sans Mono CJK SC` $\to$ `Sarasa Mono SC` $\to$ `Noto Sans CJK SC` $\to$ `FandolFang` | Inline code, code listings, SQL/CLI, aligned tables |
| Math | `STIX Two Math` $\to$ `Libertinus Math` $\to$ `Latin Modern Math` | — | Equations, operators, subscripts/superscripts |

Run `python3 scripts/build_pdf.py --check-env` to preview which fonts resolve on your current host.

### Language Mode Differences
- `zh` *(default)*: `1.34` linespread, `quanjiao` CJK punctuation, `0.16em` CJK-Latin glue, labels `图` / `表` / `代码`.
- `en`: `1.22` linespread, enabled English hyphenation (`\hyphenpenalty=150`), labels `Figure` / `Table` / `Listing`. CJK fonts remain loaded so mixed terms render cleanly.

### Rich Typography Without Clutter (How to Make Pure Text Look Refined)
Avoid flat walls of text even when using zero diagrams and zero colored boxes:
- **Four-level heading rhythm**: `\section` (major shift) $\to$ `\subsection` (sub-topic) $\to$ `\paragraph{Run-in Lead.}` (inline bold lead-in for compact sub-points without adding vertical bloat).
- **Typographic scan anchors**: use `\keyterm{...}` sparingly (1–2 per paragraph) for core concepts and `\codeinline{...}` for config keys, commands, or APIs so the eye finds structure immediately.
- **Structural variety**: alternate prose paragraphs with `description` lists (for crisp term/concept pairs), `enumerate` (for ordered logic/steps), clean `booktabs` three-line tables (for comparisons), and subtle footnotes (`\footnote{...}`) or indented quotes (`\begin{quote}...\end{quote}`) for supporting remarks.
- **Micro-typography discipline**: insert thin spaces `\,` between numbers and units (`16\,KB`, `30\,ms`, `99.9\%`), use proper en-dashes (`--`) for numeric ranges (`10--20\,ms`), and keep headings tighter to the text they introduce than to the preceding paragraph.
- **Typography serves concrete detail, never replaces it**: never use `\keyterm`, bold lead-ins, or tidy tables to dress up empty generalities. Every highlighted term, list item, and table cell must carry verifiable specifics—not vague qualifiers (`效率高`, `体验好`, `综合优势明显`). For example, write `P99 180\,ms \to 2\,ms（省去 10 万行扫描）` instead of `查询显著变快`, and `\$29/席位/月，3 人团队年省 \$4{,}200` instead of `性价比更高`.

## 2. Minimal Header & Running Chrome

```latex
\studytitle{Main Document Title}
\studysubtitle{Concise objective scope statement (optional)}
\studyshorttitle{Short Running Header Title}

\begin{document}
\makestudyheader
```

- **Running Header (Pages 2..N)**: Left = `\studyshorttitle` (falls back to `\studytitle`); Right = current section number & title; separated by a subtle `0.45pt` hairline. Keeps loose printed A4 sheets organized.
- **Footer (All Pages)**: Right-aligned minimal `1/N` page counter only. No left footer text, no decorative rules.

## 3. Semantic Environments (Optional — Use Sparingly)

> **Restraint rule:** Do not wrap every section in a colored box. For short documents, memos, and speech scripts, use **zero** boxes and rely on clean headings and whitespace. Even in multi-page technical monographs, limit callout boxes to **1–2 per document** so printed sheets remain predominantly crisp ink on white paper.

### `summarybox` — Core Conclusions
Top/bottom Oxford Navy rules + soft navy wash (`#EEF3F8`). Default title: `核心结论` (`zh`) / `Core Conclusions` (`en`).
```latex
\begin{summarybox}[Optional Title]
  ...
\end{summarybox}
```

### `conceptbox` — Mechanism, Definition, or Invariant
Clean white interior + `2.5pt` Muted Teal left accent bar + subtle outer hairline. Default title: `核心机制` / `Mechanism`.
```latex
\begin{conceptbox}[Invariant Name]
  ...
\end{conceptbox}
```

### `pitfallbox` — Boundaries, Constraints, & Failure Modes
Ultra-light Terracotta header wash (`#FBF3F1`) + `2.8pt` Terracotta left bar. Default title: `边界条件与工程约束` / `Boundaries & Failure Modes`.
```latex
\begin{pitfallbox}[Operational Constraints]
  ...
\end{pitfallbox}
```

### `formulabox` — Quantitative Model / Derivation
Soft Teal wash (`#F0F7F7`) + `2.2pt` Teal left stripe.
```latex
\begin{formulabox}[Model Title]
  \[ ... \]
\end{formulabox}
```

## 4. Figures, Tables, Code & Inline Helpers

- **Vector figure**:
  - `\studyfigure[0.98\linewidth]{figures/fig1.pdf}{Objective figure caption\label{fig:arch}}` — aligns cleanly to the centered `166mm` text block (`study` default); place `\label{...}` inside the caption brace so `\ref{...}` resolves directly to the figure number.
  - `\studyfigure*[0.98\linewidth]{figures/fig1.pdf}{Objective figure caption\label{fig:wide}}` — in `margin` mode, extends `26mm` into the right sidenote margin for extra-wide architecture diagrams.
- **Sidenote** (renders in right margin under `[margin]` mode; compact inline parenthetical under `[compact]`):
  `\sidenote[Label]{Concise technical remark.}`
- **Inline semantics**:
  - `\keyterm{Term}` — bold slate-navy sans scan anchor
  - `\codeinline{flag_name=true}` — boxed soft-tint inline code (uses `\detokenize`, so write raw `_` directly without `\_` escaping; avoid unescaped `%`)
  - `\badge{01}` — compact step/index micro-badge (optional color override `\badge[psTeal]{A}`)
- **Three-line tables (`booktabs` + `tabularx`)**:
  Use column types `L{width}`, `C{width}`, `R{width}`, and auto-wrapping `Y`. Shade the header row with `\rowcolor{psTintHead}`. For dense 5–6 column comparative tables, apply `\setlength{\tabcolsep}{4pt}\footnotesize` and keep spaces around compound operators (`A + B + C`) so columns wrap cleanly without overflow.
- **Code listings (`listings`)**:
  Clean frameless-left/right top-and-bottom rule layout with **no line numbers** (`numbers=none`) and restrained editorial color (**bold Navy keywords**, *italic muted comments*, Teal strings) so syntax hierarchy stays clear even in grayscale print. Captions are guarded with `\needspace{7\baselineskip}` so they never detach from the code block.
