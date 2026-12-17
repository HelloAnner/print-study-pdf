# Typography & Component Reference (`print-study.sty` v5.0)

## 1. Cross-Platform English Font Architecture

`print-study.sty` uses layered `\IfFontExistsTF` fallbacks so the exact same `.tex` source compiles cleanly on macOS, Linux, and Windows:

| Slot | Fallback Chain | Purpose |
| :--- | :--- | :--- |
| Main (Serif) | `Charter` $\to$ `Source Serif 4` $\to$ `Noto Serif` $\to$ `Georgia` $\to$ `Liberation Serif` $\to$ `TeX Gyre Termes` | Primary body prose (`#14171F`) — warm, authoritative screen readability |
| Sans | `Helvetica Neue` $\to$ `Inter` $\to$ `Noto Sans` $\to$ `Liberation Sans` $\to$ `Arial` $\to$ `TeX Gyre Heros` | Masthead, headings, figure captions, running headers, table headers |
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

## 3. Core Pure-English Editorial Building Blocks

Keep body pages pure white, airy, and free of noisy callout boxes. Build flagship monographs using these clean primitives:

### 3.1 Opening Lead Abstract (`leadbox`)
Clean white opening scope statement with a quiet `2pt` vertical left bar:
```latex
\begin{leadbox}
How we verified a live storage migration using production traffic itself, pushing sub-5\,ms lock-free reads from 24\% to 99.6\% without freezing feature delivery.
\end{leadbox}
```

### 3.2 Sectioning Hierarchy (`\section`, `\subsection`, `\subsubsection`)
- `\section{Why staging tests missed the bottlenecks}` renders `01 Why staging tests missed the bottlenecks` underscored by a short steel-blue accent bar fading into a whisper hairline.
- `\subsection{Two silent traps in the default configuration}` renders `1.1 Two silent traps in the default configuration`.

### 3.3 Prose, Run-In Thesis Paragraphs & Editorial Lists
- Write crisp serif paragraphs directly on pure white paper.
- Use **bold run-in lead sentences** (`\textbf{Measure the exact path you are changing, not cluster averages.} Aggregate database CPU hid...`) for failure modes and closing principles.
- Use standard `itemize` (clean steel-navy square bullet) with bold lead-ins (`\item \textbf{Checkpointing.} ...`) for mechanism breakdowns.

### 3.4 Frameless Warm-Stone Figures (`\studyfigure`)
Embed warm-stone SVG-to-PDF figures cleanly without extra borders or drop shadows:
```latex
\studyfigure[0.97\linewidth]{figures/fig1-pipeline.pdf}
  {The request input and output paths. Filled crimson dots mark observed bugs; hollow dots mark failure modes designed against.\label{fig:pipeline}}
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
