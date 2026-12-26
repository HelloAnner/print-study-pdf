# Typography & Component Reference (`print-study.sty` v7.0)

## 1. Cross-Platform CJK + Latin Font Architecture

`print-study.sty` defaults to **Warm Ivory digital paper (`#FAF9F5`)** + **Chinese prose** (`xeCJK` loaded automatically, `图`/`表` caption prefixes, `1.48` line-height, `28mm` L/R reading margins) and supports pure **English prose** via `\usepackage[en,...]{print-study}` (`use english` opt-in) and pure **white paper** via `[white]` / `[print]`. Layered `\IfFontExistsTF` fallbacks compile cleanly on macOS, Linux, and Windows:

| Slot | Fallback Chain | Purpose |
| :--- | :--- | :--- |
| CJK Serif *(default mode)* | `Songti SC` (`Regular` + `Bold`, never `Black`) $\to$ `Noto Serif CJK SC` (`Regular` + `SemiBold`/`Bold`) $\to$ `Source Han Serif SC` $\to$ `SimSun` $\to$ `FandolSong` | Primary Chinese body prose (`#141413`) — warm, balanced editorial readability |
| CJK Sans *(default mode)* | `PingFang SC` $\to$ `Hiragino Sans GB` $\to$ `Noto Sans CJK SC` $\to$ `Source Han Sans SC` $\to$ `Microsoft YaHei` $\to$ `STHeiti` $\to$ `FandolHei` | Chinese masthead, section headings, figure captions, running footer, table headers |
| Latin Serif | `Charter` $\to$ `Source Serif 4` $\to$ `Noto Serif` $\to$ `Georgia` $\to$ `Liberation Serif` $\to$ `TeX Gyre Termes` | English terms in Chinese mode & primary body prose in `[en]` mode |
| Latin Sans | `Helvetica Neue` $\to$ `Inter` $\to$ `Noto Sans` $\to$ `Liberation Sans` $\to$ `Arial` $\to$ `TeX Gyre Heros` | Latin headings, captions, table headers & numbers |
| Monospace | `Maple Mono NF CN` $\to$ `JetBrains Mono` $\to$ `Fira Code` $\to$ `Cascadia Mono` $\to$ `DejaVu Sans Mono` $\to$ `Menlo` $\to$ `Latin Modern Mono` | Section indices (`01`, `02`), inline code spans, code blocks, SQL/CLI, aligned metrics |
| Math | `STIX Two Math` $\to$ `Libertinus Math` $\to$ `Latin Modern Math` | Equations, operators, subscripts/superscripts |

Run `python3 scripts/build_pdf.py --check-env` to inspect font resolution on your current host.

---

## 2. Minimalist Anthropic Masthead & Running Chrome

```latex
\studycategory{系统架构复盘 · 2026-12-22}
\studytitle{企业级 Agent 沙箱的三代演进}
\studysubtitle{从 hostPath、S3Fuse 到云托管 MicroVM：隔离边界、文件事实源与成本收敛}
\studymeta{日期：2026-12-22 \enspace · \enspace 范围：生产基础设施}
\studyshorttitle{2026-12-22 · 企业级 Agent 沙箱演进}

\begin{document}
\makestudyheader
```

- **Masthead**: Left-aligned quiet Anthropic Clay (`#C6613F`) eyebrow, bold `21pt` warm-charcoal (`#141413`) title (**keep concise: 10–18 CJK chars / 4–9 English words; put scope, version ranges & metrics in `\studysubtitle`, never cram them into `\studytitle`**), calm secondary subtitle (`#3D3D3A`), muted metadata line (`#73726C`), and a single whisper-clean `0.6pt` warm-stone hairline (`#DEDCD1`). Zero blue bars or dark banner blocks.
- **Immutable Creation-Date Prefix (`YYYY-MM-DD `)**: Prefix every generated PDF filename and Zotero `--title` with its **initial creation date** (`2026-12-23 企业级 Agent 沙箱的三代演进.pdf`). When revising the PDF later, **never modify that creation-date prefix**—record the revision date inside `\studymeta` (`创建：2026-12-23 · 更新：2026-12-28`) instead.
- **Top Margin (Pages 2..N)**: Completely clean and unobstructed (zero top hairline or running header text) for generous editorial breathing room.
- **Footer (Pages 2..N)**: Left = `\studyshorttitle` (`#87867F`); Right = minimal `1/N` page counter (`#73726C`). Page 1 shows only the right-aligned page counter.

---

## 3. Core Editorial Building Blocks (Chinese Default + `[en]` Opt-In)

Keep body pages serene warm ivory (`#FAF9F5`), airy, and free of noisy callout boxes. Build flagship monographs using these clean primitives:

### 3.1 Opening Lead Abstract (`leadbox`) — Short, Multi-Paragraph Core Verdict
Seamless warm-ivory opening conclusion with a quiet `1.8pt` Anthropic Clay (`#D97757`) vertical left rule. **Strict discipline**: keep total length to **70–130 CJK chars (~4–6 lines)** split into **2–3 crisp micro-paragraphs (1–2 lines each)** so the reader grasps the core conclusion and viewpoint in 5 seconds. **Never** write generic background preambles or semicolon-chained chapter catalogs (`本文依次回答十个问题：A；B；C……`).
```latex
\begin{leadbox}
\textbf{核心结论：}高并发写入下 InnoDB 抖动的根因不是磁盘瓶颈，而是深分页回表与 RR 间隙锁叠加放大了热点冲突。

通过游标翻页、覆盖索引与 RC 隔离级别三项改动，线上 5\,ms 无锁查询占比从 24\% 提升至 99.6\%，死锁告警归零。

\textbf{适用边界：}强依赖幻读防护的对账批处理仍保留 RR，读写链路严格按事务语义分流。
\end{leadbox}
```

### 3.2 Sectioning Hierarchy (`\section`, `\subsection`, `\subsubsection`) — Keep Headings Short!
- **Length budget (TOC-scannable)**: `\section` **4–12 CJK chars** (`<= 14`, or 2–6 English words); `\subsection` **4–12 CJK chars** (`<= 15`); `\subsubsection` **4–10 CJK chars**.
- **Strictly ban**: colon-chains (`XX：A、B 与 C`), multi-item lists in headings, and dates/ticket IDs/raw counts crammed into headings—put concrete dates, numbers, and issue IDs in the opening prose sentence instead.
- `\section{为什么测试环境拦不住瓶颈}` renders monospace muted `01` (`#73726C`) + bold `#141413` sans title with generous `22pt` top spacing and **zero underlines or colored bars**.
- `\subsection{默认配置里的两处陷阱}` renders monospace muted `1.1` + clean `#141413` sans title.

### 3.3 Prose, Paragraph Pacing, Run-In Thesis Paragraphs & Restrained Lists
- **Breathable short paragraphs — NEVER giant text bricks AND NEVER AI bullet soup**:
  - On `154mm` measure (~38–40 CJK chars/line), keep every Chinese body paragraph to **70–150 CJK chars (2–4 sentences, ~2.5–4.5 visual lines)**, hard ceiling **≤ 190–220 chars (~5–6 lines)**; English body paragraphs **45–95 words (3–5 lines)**, hard ceiling **≤ 120–140 words**.
  - **One logical beat per paragraph**: split whenever a paragraph crosses ~5 visual lines (e.g., Paragraph 1 states the observed failure & metric; Paragraph 2 explains the root mechanism; Paragraph 3 states the design choice or boundary). Mix 3–4 line derivation paragraphs with crisp 1–2 line verdict/pivot paragraphs for editorial rhythm.
- Write crisp warm-charcoal serif paragraphs (`#141413`) directly on `#FAF9F5` ivory paper.
- Use **bold run-in lead sentences** (`\textbf{盯紧你要改的那条热路径，别被集群平均指标糊弄。} ...`) sparingly (10–20 Chinese chars per bold span—avoid bolding whole paragraphs).
- **Use `itemize` sparingly** (soft warm-gray round bullet `•`, `#5E5D59`) strictly for genuinely parallel discrete items (3–5 concrete config knobs, invariants, or failure boundaries, each 1–2 sentences / ≤ 80–120 chars)—never turn flowing causal explanations into an AI-flavor `- **概念A**：长段` checklist wall.

### 3.4 Frameless Warm-Stone Figures (`\studyfigure`)
Embed rounded warm-stone SVG-to-PDF figures cleanly without extra borders. Follow Anthropic's caption hierarchy: **bold lead-in sentence (`#141413`)** stating the headline takeaway + regular muted explanation (`#5E5D59`):
```latex
\studyfigure[0.99\linewidth]{figures/fig1-pipeline.pdf}
  {\textbf{核心请求链路与故障锚点。} 实心陶土红点代表线上实际踩过的故障，空心圈代表设计期已规避的风险。\label{fig:pipeline}}
```
In `[margin]` mode, `\studyfigure*` extends `26mm` into the right margin for wide graphics.

---

## 4. Tables, Code Blocks, Inline Helpers & Optional Components

- **Inline semantics**:
  - `\codeinline{SELECT ... FOR UPDATE}` — quiet warm oatmeal (`#F0EEE6`) inline code span with warm charcoal ink (`#262624`, raw `_` supported via `\detokenize`). **Discipline**: use `\codeinline` only for real commands, config keys, paths, error codes, and API symbols—write plain product/component names (`PathGuard`, `Landlock`, `MicroVM`) in regular body font so prose stays smooth and uninterrupted.
  - `\keyterm{Term}` — clean bold warm-charcoal emphasis.
  - `\tagpill[psTeal]{Recommended}` — understated warm pastel status tag (use sparingly in tables).
- **Warm Editorial Tables (`studytable` + `\thcell`)**:
  Warm oatmeal header (`\rowcolor{psTableHeader}` `#F0EEE6` + `#141413` bold `\thcell`), `1.22` table leading, warm-stone borders (`#DEDCD1`), and barely-there `#F5F4ED` alternating rows:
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
- **Warm-Paper Code Blocks (`codeblock` & `lstlisting`)**:
  Clean warm `#F5F4ED` surface with `#F0EEE6` header strip, `#DEDCD1` hairline frame, clay keywords (`#C6613F`), sage strings (`#4F7358`), and warm-gray comments (`#73726C`):
  ```latex
  \begin{codeblock}[language=SQL]{SQL · Concurrent gap-lock deadlock trace}
  SELECT * FROM orders WHERE user_id = 20 FOR UPDATE;
  INSERT INTO orders(user_id, amt) VALUES (20, 99);
  \end{codeblock}
  ```
- **Optional Quiet Components** (omit in default box-free monographs; available for special layouts such as `[margin]`):
  `summarybox`, `conceptbox`, `insightbox`, `pitfallbox`, `formulabox`, `pullquote`, `metricgrid`/`\metriccard`, `comparegrid`/`\comparecard`, `steplist`/`\stepitem`, and `\sidenote`.
