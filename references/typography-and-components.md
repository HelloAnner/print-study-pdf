# Typography & Component Reference (`print-study.sty` v4.0)

## 1. Cross-Platform Bilingual Font Architecture

`print-study.sty` uses layered `\IfFontExistsTF` fallbacks so the exact same `.tex` source compiles cleanly on macOS, Linux, and Windows:

| Slot | Latin / Math Fallback Chain | CJK Fallback Chain | Purpose |
| :--- | :--- | :--- | :--- |
| Main (Serif) | `Charter` $\to$ `Source Serif 4` $\to$ `Noto Serif` $\to$ `Georgia` $\to$ `Liberation Serif` $\to$ `TeX Gyre Termes` | `Noto Serif CJK SC` $\to$ `Source Han Serif SC` $\to$ `Songti SC` $\to$ `SimSun` $\to$ `FandolSong` | English primary prose (`#14171F`) & Chinese companion prose (`#4A5568`) |
| Sans | `Helvetica Neue` $\to$ `Inter` $\to$ `Noto Sans` $\to$ `Liberation Sans` $\to$ `Arial` $\to$ `TeX Gyre Heros` | `Noto Sans CJK SC` $\to$ `Source Han Sans SC` $\to$ `STHeiti`/`Heiti SC Medium` $\to$ `Microsoft YaHei` $\to$ `WenQuanYi Micro Hei` $\to$ `FandolHei` | Masthead, headings, figure captions, running headers, table headers |
| Monospace | `Maple Mono NF CN` $\to$ `JetBrains Mono` $\to$ `Fira Code` $\to$ `Cascadia Mono` $\to$ `DejaVu Sans Mono` $\to$ `Menlo` $\to$ `Latin Modern Mono` | `Maple Mono NF CN` $\to$ `Noto Sans Mono CJK SC` $\to$ `Sarasa Mono SC` $\to$ `Noto Sans CJK SC` $\to$ `FandolFang` | Inline code spans, code blocks, SQL/CLI, aligned metrics |
| Math | `STIX Two Math` $\to$ `Libertinus Math` $\to$ `Latin Modern Math` | — | Equations, operators, subscripts/superscripts |

Run `python3 scripts/build_pdf.py --check-env` to inspect font resolution on your current host.

---

## 2. Bilingual Masthead & Running Chrome

```latex
\studycategory{SYSTEMS ENGINEERING · 2026-12-17}
\studytitle{Migrating a High-Throughput API Without Downtime}
\studytitlezh{高吞吐 API 无停机迁移工程实践}
\studymeta{Published: 2026-12-17 \enspace · \enspace Bilingual Edition (English + 中文对照)}
\studyshorttitle{2026-12-17 · 高吞吐 API 无停机迁移}

\begin{document}
\makestudyheader
```

- **Masthead**: Left-aligned quiet uppercase steel-blue eyebrow, bold `20pt` English title, bold `12.8pt` deep-navy Chinese secondary title, quiet muted metadata line, and crisp two-tone horizontal rule (`26mm` steel-navy + whisper `#E5E9F0` rule). Zero dark banner blocks.
- **Running Header (Pages 2..N)**: Left = `\studyshorttitle`; Right = current section number + Chinese title (automatically set by `\bisection`); separated by a subtle `0.45pt` `#E5E9F0` hairline.
- **Footer (All Pages)**: Right-aligned minimal `1/N` page counter.

---

## 3. Core Bilingual Paired-Block Macros (Signature Style)

Keep body pages pure white, airy, and free of noisy callout boxes. Build every page using these six clean primitives:

### 3.1 Opening Bilingual Lead (`\bilead`)
Left-ruled opening scope statement (English on top, quiet Chinese below):
```latex
\bilead
  {How we verified a live storage migration using production traffic itself, cutting P99 latency from 180\,ms to 2\,ms without freezing feature delivery.}
  {我们如何以生产流量本身作为验证基准推进存储引擎迁移，在不冻结业务迭代的前提下将 P99 延迟从 180\,ms 压降至 2\,ms。}
```

### 3.2 Bilingual Section & Subsection Headings (`\bisection`, `\bisubsection`)
```latex
\bisection{Why migrate?}{为什么选择迁移？}
\bisubsection{Incremental or all at once?}{渐进式改造，还是一步到位？}
```
`\bisection` renders `01 Why migrate?` over `为什么选择迁移？` with a short steel-blue accent bar fading into a whisper hairline, and automatically updates both PDF bookmarks and the running header.

### 3.3 Bilingual Body Paragraphs (`\bipara`)
Primary English serif prose directly on white canvas, tightly paired with a quiet `9.2pt` left-bar Chinese companion underneath (smoothly breakable across pages):
```latex
\bipara
  {\textbf{The tests were incomplete.} Just 20 binary options make over a million combinations—12 days of tests at one second each, before even varying payloads.}
  {测试覆盖并不完整。仅仅 20 个二元开关就能产生超过一百万种组合——哪怕每条测试只需一秒，在尚未变化请求负载之前全部跑完也需要整整 12 天。}
```
Use `\bipara{\textbf{Bold thesis sentence.} Supporting details...}{...}` for **run-in lead paragraphs** (ideal for failure analyses and closing principles).

### 3.4 Bilingual Editorial Bullet Lists (`bilist` + `\biitem`)
Clean square bullet with bold English lead, English prose, and quiet indented Chinese underneath (zero redundant boxes):
```latex
\begin{bilist}
  \biitem{Checkpointing.}
    {Both versions process a request through identical stages: validate, resolve limits, build prompt. Comparing outputs stage-by-stage pinpoints the first divergence (Figure~\ref{fig:checkpoint}).}
    {检查点（Checkpointing）。两个版本按完全相同的阶段处理请求：校验、解析限额、构造提示词。逐阶段比对输出即可定位首次出现分歧的环节（图~\ref{fig:checkpoint}）。}
\end{bilist}
```

### 3.5 Bilingual Narrative Figures (`\bifigure`)
Frameless placement of a warm-stone SVG-to-PDF graphic with English narrative caption + Chinese caption directly beneath:
```latex
\bifigure[0.97\linewidth]{figures/fig1-pipeline.pdf}
  {The request input and output paths. Filled crimson dots mark observed bugs; hollow dots mark failure modes designed against.\label{fig:pipeline}}
  {请求的输入与输出路径。实心红点表示线上发现的差异 Bug，空心红点表示在架构设计阶段提前规避的风险。}
```

### 3.6 Standalone Chinese Companion (`\zhnote`)
When mixing math equations or code blocks between English and Chinese, attach a left-bar Chinese note anywhere via `\zhnote{...}`.

---

## 4. Tables, Code Blocks, Math & Optional Components

- **Inline semantics**:
  - `\codeinline{SELECT ... FOR UPDATE}` — borderless soft Slate-100 inline code span (raw `_` supported via `\detokenize`)
  - `\keyterm{Term}` — clean bold charcoal emphasis
  - `\tagpill[psTeal]{Recommended}` — understated pastel status tag (use sparingly in tables)
- **Editorial Tables (`studytable` + `\thcell`)**:
  Light-slate header (`\rowcolor{psTableHeader}` + `\thcell{...}`), tight `1.16` table leading, and whisper `#F8FAFC` zebra rows—easy to read and annotate:
  ```latex
  \begin{studytable}[htbp]
    \caption{Isolation levels, locking behavior, and production trade-offs}
    \begin{tabularx}{\linewidth}{L{3.0cm} Y L{3.2cm}}
      \toprule
      \rowcolor{psTableHeader}
      \thcell{Level} & \thcell{Read / Write Mechanism} & \thcell{Production Trade-Off} \\
      \midrule
      \textbf{Read Committed} & New ReadView per statement; Record Lock only & Lower deadlock rate under bursty writes \\
      \textbf{Repeatable Read} & Reuses first ReadView; Next-Key Lock on writes & Consistent batch snapshots; gap-lock risk \\
      \bottomrule
    \end{tabularx}
  \end{studytable}
  ```
- **Light-Header Code Blocks (`codeblock` & `lstlisting`)**:
  Clean soft `#F8FAFC` surface with subtle `#F1F5F9` header strip and calm syntax highlighting (zero heavy black bars):
  ```latex
  \begin{codeblock}[language=SQL]{SQL · Concurrent gap-lock deadlock trace}
  SELECT * FROM orders WHERE user_id = 20 FOR UPDATE;
  INSERT INTO orders(user_id, amt) VALUES (20, 99);
  \end{codeblock}
  ```
- **Optional Monolingual Components** (retained for `[zh]` / `[en]` or special layouts, omit in default bilingual essays to keep pages clean):
  `leadbox`, `summarybox`, `conceptbox`, `insightbox`, `pitfallbox`, `formulabox`, `pullquote`, `metricgrid`/`\metriccard`, `comparegrid`/`\comparecard`, `steplist`/`\stepitem`, and `\sidenote` (active in `[margin]` mode).
