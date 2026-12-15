# Typography & Component Reference (`print-study.sty` v3.1)

## 1. Cross-Platform Bilingual Font Architecture

`print-study.sty` uses layered `\IfFontExistsTF` fallbacks so the exact same `.tex` source compiles cleanly on macOS, Linux, and Windows (down to Tectonic/TeX Live built-in fonts if optional system fonts are missing):

| Slot | Latin / Math Fallback Chain | CJK Fallback Chain | Purpose |
| :--- | :--- | :--- | :--- |
| Main (Serif) | `Charter` $\to$ `Source Serif 4` $\to$ `Noto Serif` $\to$ `Georgia` $\to$ `Liberation Serif` $\to$ `TeX Gyre Termes` | `Noto Serif CJK SC` $\to$ `Source Han Serif SC` $\to$ `Songti SC` $\to$ `SimSun` $\to$ `FandolSong` | Body prose — calm, authoritative screen readability |
| Sans | `Helvetica Neue` $\to$ `Inter` $\to$ `Noto Sans` $\to$ `Liberation Sans` $\to$ `Arial` $\to$ `TeX Gyre Heros` | `Noto Sans CJK SC` $\to$ `Source Han Sans SC` $\to$ `STHeiti`/`Heiti SC Medium` $\to$ `Microsoft YaHei` $\to$ `WenQuanYi Micro Hei` $\to$ `FandolHei` | Masthead, headings, KPI strips, tables, captions, callouts |
| Monospace | `Maple Mono NF CN` $\to$ `JetBrains Mono` $\to$ `Fira Code` $\to$ `Cascadia Mono` $\to$ `DejaVu Sans Mono` $\to$ `Menlo` $\to$ `Latin Modern Mono` | `Maple Mono NF CN` $\to$ `Noto Sans Mono CJK SC` $\to$ `Sarasa Mono SC` $\to$ `Noto Sans CJK SC` $\to$ `FandolFang` | Inline code spans, code blocks, SQL/CLI, aligned metrics |
| Math | `STIX Two Math` $\to$ `Libertinus Math` $\to$ `Latin Modern Math` | — | Equations, operators, subscripts/superscripts |

Run `python3 scripts/build_pdf.py --check-env` to preview which fonts resolve on your current host.

### Language Mode Differences
- `zh` *(default)*: `1.42` study / `1.36` compact linespread, `quanjiao` CJK punctuation, `0.16em` CJK-Latin glue, labels `图` / `表` / `代码`.
- `en`: `1.30` study / `1.24` compact linespread, enabled English hyphenation (`\hyphenpenalty=150`), labels `Figure` / `Table` / `Listing`. CJK fonts remain loaded so mixed terms render cleanly.

---

## 2. Clean Editorial Masthead & Running Chrome

```latex
\studycategory{SYSTEM ARCHITECTURE}       % Optional quiet steel-blue eyebrow
\studytitle{Main Document Title}
\studysubtitle{Concise scope statement (optional)}
\studymeta{Scope: InnoDB 8.0 · Storage & Concurrency} % Optional muted meta line
\studyshorttitle{Short Running Header Title}

\begin{document}
\makestudyheader
```

- **Gallery-White Editorial Masthead**: Left-aligned bold `19pt` charcoal title, optional quiet eyebrow & subtitle, optional muted metadata line, grounded by a crisp two-tone accent hairline (`26mm` steel-navy bar + whisper `#E5E9F0` rule). Zero dark banner blocks so page 1 stays open and effortless to annotate.
- **Running Header (Pages 2..N)**: Left = `\studyshorttitle` (falls back to `\studytitle`); Right = current section number & title; whisper-thin `#E5E9F0` rule.
- **Footer (All Pages)**: Clean right-aligned `1 / N` page counter only.

---

## 3. Rich, Low-Noise Layout Component Toolkit

All components are built on pure white or barely-there surfaces with fine structural rules (no heavy drop shadows, no dark fills, no loud rainbow boxes) so reader highlights and drawn boxes always stand out clearly.

### 3.1 Economist-Style KPI Metric Strip (`metricgrid` + `\metriccard`)
Present 2, 3, or 4 headline numbers cleanly using open top-rule columns instead of bulky boxed cards:
```latex
\begin{metricgrid}[3]
  \metriccard[psPrimaryLight]{180\,ms → 2\,ms}{P99 延迟降幅}{游标分页替代深层 OFFSET 扫描}
  \metriccard[psTeal]{1{,}800 万行}{3 层 B+Tree 容量}{单页 16\,KB，点查 ≤ 1 次磁盘 I/O}
  \metriccard[psAlert]{30\%--60\%}{UUID 主键写吞吐损失}{随机写入导致高频页分裂}
\end{metricgrid}
```

### 3.2 Side-by-Side Comparison Columns (`comparegrid` + `\comparecard`)
Compare two options, mechanisms, or trade-offs side by side with quiet top accent rules on a barely-there `#F8FAFC` surface:
```latex
\begin{comparegrid}[2]
  \comparecard[psTeal]{Read Committed (RC) \hfill \tagpill[psTeal]{高并发首选}}{
    每条 \codeinline{SELECT} 新建 ReadView；写仅加 Record Lock，显著降低死锁概率。
  }
  \comparecard[psPrimaryLight]{Repeatable Read (RR) \hfill \tagpill[psPrimaryLight]{MySQL 默认}}{
    事务首次读固定 ReadView；当前读加 Next-Key Lock 封锁间隙，适合对账快照一致场景。
  }
\end{comparegrid}
```

### 3.3 Open Numbered Stepper (`steplist` + `\stepitem`)
Render diagnostic workflows, implementation phases, or checklists cleanly on white paper with crisp outlined number circles and whisper dividers (non-breakable per step so titles never split from bodies):
```latex
\begin{steplist}
  \stepitem[psPrimaryLight]{执行计划与扫描放大比}{通过 \codeinline{EXPLAIN ANALYZE} 核查 \codeinline{actual rows} 与返回行数比值。}
  \stepitem[psTeal]{锁等待图与死锁上下文}{通过 \codeinline{SHOW ENGINE INNODB STATUS} 定位冲突锁模式。}
  \stepitem[psAmber]{写路径幂等化改造}{以唯一索引 + \codeinline{ON DUPLICATE KEY UPDATE} 替代显式间隙锁。}
\end{steplist}
```

### 3.4 Editorial Lead-In & Pull-Quote (`leadbox`, `pullquote`)
- `leadbox`: Clean white opening scope block with a subtle slate left rule.
- `pullquote`: Clean white statement block with a muted indigo left rule and optional attribution.

### 3.5 Quiet Left-Bar Semantic Callouts (All Smoothly Breakable Across Pages)
- **`summarybox`** — Whisper ice wash (`#F4F7FB`), `2.2pt` steel-blue left rule, hairline top/bottom dividers. Default title: `核心结论` / `Executive Summary`.
- **`conceptbox`** — Pure white interior, `2.2pt` sage-teal left rule. Default title: `核心机制` / `Core Mechanism`.
- **`insightbox`** — Ultra-light parchment wash (`#FDFBF6`), `2.2pt` ochre left rule. Default title: `关键权衡与洞察` / `Key Trade-Off & Insight`.
- **`pitfallbox`** — Barely-there rose mist (`#FDF7F7`), `2.2pt` muted-crimson left rule, quiet top/bottom rules. Default title: `边界条件与工程约束` / `Boundaries & Failure Modes`.
- **`formulabox`** — Barely-there mist tint (`#F3FAFA`) with `2pt` sage-teal left stripe for display equations and quantitative models.

---

## 4. Tables, Code Blocks, Figures & Inline Helpers

### Clean Light-Header Zebra Tables (`studytable` + `\thcell`)
Wrap tables in `studytable` for tight balanced row leading (`1.16`), subtle alternating `#FFFFFF` / `#F8FAFC` zebra rows, and crisp light-slate header styling (`\rowcolor{psTableHeader}` + `\thcell{...}`):
```latex
\begin{studytable}[htbp]
  \caption{方案关键指标与适用边界对比}
  \begin{tabularx}{\linewidth}{L{2.8cm} Y Y L{2.8cm}}
    \toprule
    \rowcolor{psTableHeader}
    \thcell{方案} & \thcell{实测优势} & \thcell{代价与限制} & \thcell{切换阈值} \\
    \midrule
    \textbf{单库索引优化} & 点查 P99 $< 2$\,ms & 单机写上限 15k TPS & 日增 $< 500$ 万行 \\
    \textbf{按租户分库} & 水平扩至 80k TPS & 50--200\,ms 异步延迟 & 持续 $> 15$k TPS \\
    \bottomrule
  \end{tabularx}
\end{studytable}
```
*(For dense 5–6 column tables, add `\setlength{\tabcolsep}{4.5pt}\footnotesize`.)*

### Light-Header Syntax-Highlighted Code Blocks (`codeblock` & `lstlisting`)
Use `codeblock` for a clean rounded code container with a soft `#F1F5F9` header strip and calm syntax highlighting (steel-blue bold keywords, sage-teal strings, muted italic comments):
```latex
\begin{codeblock}[language=SQL]{SQL · RR 隔离级别并发死锁时序}
SELECT * FROM orders WHERE user_id = 20 FOR UPDATE;
INSERT INTO orders(user_id, amt) VALUES (20, 99);
\end{codeblock}
```

### Frameless Vector Figures (`\studyfigure`)
`\studyfigure[0.99\linewidth]{figures/fig1.pdf}{Objective figure caption\label{fig:arch}}` embeds the vector PDF cleanly without wrapping it in redundant extra frames or shadows. In `[margin]` mode, `\studyfigure*` extends `26mm` into the right margin.

### Quiet Inline Semantic Helpers
- `\keyterm{Term}` — bold Steel Navy sans scan anchor
- `\codeinline{flag_name=true}` — borderless soft Slate-100 inline code span (raw `_` supported via `\detokenize`)
- `\tagpill[psTeal]{Recommended}` — understated low-saturation status tag (colors: `psPrimaryLight`, `psTeal`, `psAmber`, `psAlert`)
- `\badge[psPrimary]{01}` — compact solid micro-badge
- `\sidenote[Label]{Note}` — right-margin commentary in `[margin]` mode; quiet muted parenthetical in single-column modes

### Color Palette Tokens
`psInk`, `psInkSoft`, `psMuted`, `psBorder`, `psRule`, `psSurface`, `psSurfaceAlt`, `psTableHeader`, `psPrimary`, `psPrimaryLight`, `psTeal`, `psAmber`, `psAlert`, `psViolet` (plus whisper washes `psPrimarySoft`, `psTealSoft`, `psAmberSoft`, `psAlertSoft`, `psVioletSoft`).
