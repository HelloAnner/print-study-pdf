# Typography & Component Reference (`print-study.sty` v6.0)

## 1. Cross-Platform CJK + Latin Font Architecture

`print-study.sty` defaults to **Chinese prose** (`xeCJK` loaded automatically, `图`/`表` caption prefixes, `1.42` line-height) and supports pure **English prose** via `\usepackage[en,...]{print-study}` (`use english` opt-in). Layered `\IfFontExistsTF` fallbacks compile cleanly on macOS, Linux, and Windows:

| Slot | Fallback Chain | Purpose |
| :--- | :--- | :--- |
| CJK Serif *(default mode)* | `Songti SC` $\to$ `Noto Serif CJK SC` $\to$ `Source Han Serif SC` $\to$ `SimSun` $\to$ `FandolSong` | Primary Chinese body prose (`#14171F`) — calm, crisp editorial readability |
| CJK Sans *(default mode)* | `PingFang SC` $\to$ `Hiragino Sans GB` $\to$ `Noto Sans CJK SC` $\to$ `Source Han Sans SC` $\to$ `Microsoft YaHei` $\to$ `STHeiti` $\to$ `FandolHei` | Chinese masthead, section headings, figure captions, running headers, table headers |
| Latin Serif | `Charter` $\to$ `Source Serif 4` $\to$ `Noto Serif` $\to$ `Georgia` $\to$ `Liberation Serif` $\to$ `TeX Gyre Termes` | English terms in Chinese mode & primary body prose in `[en]` mode |
| Latin Sans | `Helvetica Neue` $\to$ `Inter` $\to$ `Noto Sans` $\to$ `Liberation Sans` $\to$ `Arial` $\to$ `TeX Gyre Heros` | Latin headings, captions, table headers & numbers |
| Monospace | `Maple Mono NF CN` $\to$ `JetBrains Mono` $\to$ `Fira Code` $\to$ `Cascadia Mono` $\to$ `DejaVu Sans Mono` $\to$ `Menlo` $\to$ `Latin Modern Mono` | Inline code spans, code blocks, SQL/CLI, aligned metrics |
| Math | `STIX Two Math` $\to$ `Libertinus Math` $\to$ `Latin Modern Math` | Equations, operators, subscripts/superscripts |

Run `python3 scripts/build_pdf.py --check-env` to inspect font resolution on your current host.

---

## 2. Clean Editorial Masthead & Running Chrome

```latex
\studycategory{SYSTEMS ENGINEERING · 2026-12-17}
\studytitle{Migrating a High-Throughput API Without Downtime}
\studysubtitle{Optional concise scope statement grounding the architecture and metrics}
\studymeta{Published: 2026-12-17 \enspace · \enspace Scope: Production Infrastructure}
\studyshorttitle{2026-12-17 · High-Throughput API Migration}

\begin{document}
\makestudyheader
```

- **Masthead**: Left-aligned quiet uppercase steel-blue eyebrow, bold `20.5pt` charcoal title, optional calm slate subtitle, quiet muted metadata line, and crisp two-tone horizontal rule (`26mm` steel-navy + whisper `#E5E9F0` rule). Zero dark banner blocks.
- **Running Header (Pages 2..N)**: Left = `\studyshorttitle`; Right = current section number & title; separated by a subtle `0.45pt` `#E5E9F0` hairline.
- **Footer (All Pages)**: Right-aligned minimal `1/N` page counter.

---

## 3. Core Editorial Building Blocks (Chinese Default + `[en]` Opt-In)

Keep body pages pure white, airy, and free of noisy callout boxes. Build flagship monographs using these clean primitives (default Chinese shown below; pass `[en]` when English prose is requested):

### 3.1 Opening Lead Abstract (`leadbox`)
Clean white opening scope statement with a quiet `2pt` vertical left bar:
```latex
\begin{leadbox}
拆解高并发写入下 InnoDB 的 B+Tree 页布局与锁边界——靠游标翻页、覆盖索引和 RC 隔离级别，把 5\,ms 无锁查询占比从 24\% 拉到 99.6\%。
\end{leadbox}
```

### 3.2 Sectioning Hierarchy (`\section`, `\subsection`, `\subsubsection`)
- `\section{为什么测试环境拦不住线上瓶颈}` renders `01 为什么测试环境拦不住线上瓶颈` underscored by a short steel-blue accent bar fading into a whisper hairline.
- `\subsection{默认配置里藏着两处静音陷阱}` renders `1.1 默认配置里藏着两处静音陷阱`.

### 3.3 Prose, Run-In Thesis Paragraphs & Editorial Lists
- Write crisp serif paragraphs directly on pure white paper—natural Chinese by default (zero AI clichés or translationese), or plain English in `[en]` mode.
- Use **bold run-in lead sentences** (`\textbf{盯紧你要改的那条热路径，别被集群平均指标糊弄。} 六月那两次漏索引回退...`) for failure modes and closing judgments.
- Use standard `itemize` (clean steel-navy square bullet) with bold lead-ins (`\item \textbf{ReadView 的复用粒度。} ...`) for mechanism breakdowns.

### 3.4 Frameless Warm-Stone Figures (`\studyfigure`)
Embed warm-stone SVG-to-PDF figures cleanly without extra borders or drop shadows—both the SVG labels and the `\studyfigure` caption match the PDF prose language (Chinese by default, plain English in `[en]` mode):
```latex
\studyfigure[0.97\linewidth]{figures/fig1-pipeline.pdf}
  {核心请求链路与故障锚点。实心红点代表线上实际踩过的故障，空心红圈代表设计期已规避的风险。\label{fig:pipeline}}
```
In `[margin]` mode, `\studyfigure*` extends `26mm` into the right margin for wide graphics.

---

## 4. Tables, Code Blocks, Inline Helpers & Optional Components

- **Inline semantics**:
  - `\codeinline{SELECT ... FOR UPDATE}` — borderless soft Slate-100 inline code span (raw `_` supported via `\detokenize`)
  - `\keyterm{Term}` — clean bold charcoal emphasis
  - `\tagpill[psTeal]{Recommended}` — understated pastel status tag (use sparingly in tables)
- **Editorial Tables (`studytable` + `\thcell`)**:
  Light-slate header (`\rowcolor{psTableHeader}` + `\thcell{...}`), tight `1.16` table leading, and whisper `#F8FAFC` zebra rows:
  ```latex
  \begin{studytable}[htbp]
    \caption{Isolation levels, locking behavior, and production trade-offs}
    \begin{tabularx}{\linewidth}{L{3.0cm} Y L{3.6cm}}
      \toprule
      \rowcolor{psTableHeader}
      \thcell{Isolation Level} & \thcell{Read / Write Implementation} & \thcell{Production Trade-Off} \\
      \midrule
      \textbf{Read Committed} & Fresh ReadView per statement; Record Lock only & Lower deadlock rate under bursty writes \\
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
- **Optional Quiet Components** (omit in default box-free monographs; available for special layouts such as `[margin]`):
  `summarybox`, `conceptbox`, `insightbox`, `pitfallbox`, `formulabox`, `pullquote`, `metricgrid`/`\metriccard`, `comparegrid`/`\comparecard`, `steplist`/`\stepitem`, and `\sidenote`.
