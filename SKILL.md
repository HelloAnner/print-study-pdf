---
name: print-study-pdf
description: >-
  Generate polished, clean, visually rich A4 digital PDFs for technical
  monographs, research reports, architecture specs, and actionable guides using
  LaTeX (KOMA-Script + Tectonic/XeLaTeX) and refined vector SVG/chart graphics.
  Crafted purely for high-DPI screen reading and effortless reader annotation
  (highlighting, underlining, and box-drawing in PDF/Zotero readers): clean
  gallery-white canvas, calm low-noise editorial palette, crisp editorial
  masthead, Economist-style KPI strips, side-by-side comparison columns, quiet
  left-bar callouts, open numbered steppers, light-header zebra tables, clean
  syntax-highlighted code blocks, and modern vector diagrams & charts—with zero
  heavy dark blocks or flashy visual clutter. Enforces concrete, detail-dense
  writing backed by real numbers, named cases, exact configs/steps, and
  verifiable trade-offs—strictly banning vague generalities and hollow
  platitudes (严禁泛泛而谈与假大空). Supports Chinese/bilingual and English.
---

# Modern Digital Editorial PDF (`print-study-pdf`)

Create **clean, refined, visually rich A4 digital PDFs** built on **KOMA-Script (`scrartcl`) + Tectonic / XeLaTeX** and **modern vector SVG/chart graphics**, designed purely for crisp digital reading and active reader annotation (desktop PDF readers, tablets, Zotero Reader).

Design philosophy synthesizes:
- **Clean Modern Editorial Craft (Apple / Economist / Nature / Stripe Docs Aesthetic)**: authoritative, spacious, and visually varied without ever turning flashy or noisy. Avoid heavy dark banners, solid dark table headers, drop-shadow overload, and loud saturated multi-color boxes—**the page stays gallery-white and calm so the reader's own highlights, underlines, and hand-drawn annotation boxes stand out with 100% clarity**.
- **Rich Structural Variety Without Clutter**: never dump monotonous walls of plain text. Build clear visual rhythm and scannability through clean architectural components: an airy editorial masthead (`\makestudyheader`), Economist-style top-rule KPI metric strips (`metricgrid`), side-by-side comparison columns (`comparegrid`), whisper-light left-bar callouts (`summarybox`, `conceptbox`, `insightbox`, `pitfallbox`, `formulabox`, `leadbox`, `pullquote`), open numbered steppers (`steplist`), light-header zebra tables (`studytable`), light-header syntax-highlighted code cards (`codeblock`), and **refined modern vector diagrams & data charts**.
- **Calm, Low-Noise Digital Palette**: engineered for comfortable long-form screen reading and zero interference with reader highlights—anchored by **Deep Charcoal Ink (`#18202C`)**, **Steel Navy (`#1E3A5F` / `#2B5B9E`)**, **Muted Sage-Teal (`#1D6B73`)**, **Muted Ochre (`#9A5B13`)**, and **Muted Crimson (`#A63437`)** on pure white (`#FFFFFF`) and whisper-light cool surfaces (`#F8FAFC` / `#F1F5F9`).
- **Crisp Modern Vector Diagrams & Data Charts**: clean rounded geometry, soft light panel headers, calm harmonious pastel fills, smooth Bezier/rounded-elbow routing, generous whitespace, and direct data labels—zero dated monochrome hatch/stipple patterns and zero heavy black bars.
- **Cross-Platform Bilingual Chinese & English Excellence**: automatic font fallback chains across macOS, Linux, and Windows (`Charter` / `Source Serif 4` / `Noto Serif` / `TeX Gyre Termes` + `Noto Serif CJK SC` / `Songti SC` / `FandolSong` for body prose; `Helvetica Neue` / `Inter` / `Noto Sans` + `Noto Sans CJK SC` / `STHeiti` / `FandolHei` for headings/tables/charts; `STIX Two Math` / `Latin Modern Math` for equations; `Maple Mono NF CN` / `JetBrains Mono` / `DejaVu Sans Mono` for aligned code).

## Editorial Discipline (Strict Rules)

Every generated PDF must read like a **serious technical monograph, executive research report, or actionable practitioner handbook**—rich in structural clarity, calm and effortless to annotate, and zero fluff:

1. **Concrete Substance & Detail Depth (有细节、有具体，严禁假大空)** — *Non-negotiable priority*:
   - **Ban hollow abstractions & universal platitudes (严禁假大空与正确废话)**: Never write empty slogans, consulting jargon (`赋能`, `抓手`, `闭环`, `打通`, `生态`, `矩阵`, `系统性提升`, `全面优化`, `构建核心壁垒`, `把握趋势红利`, `加强风控`, `因地制宜`), or generic textbook principles. Run the **Subject-Swap Test (换主语测试)**: if a sentence still sounds "true" after swapping out the system, company, product, or person for a completely different one, it is empty fluff—either anchor it with hard specifics or delete it.
   - **Anchor every core claim with concrete specifics (每一核心论断必须落到具体锚点)**:
     - *Technical / Engineering*: exact module/API/config names, real parameters & units (`16\,KB`, `TTL 30--60\,s`, `P99 180\,ms \to 2\,ms`, `> 15k TPS`), decisive code/SQL/CLI snippets (8–20 lines), state traces, exact error codes, and failure boundaries.
     - *Business / Market / Product Research*: named companies, competitors, and products; concrete pricing tiers, cost structures, unit economics (CAC/LTV/gross margin), conversion/retention figures, buyer personas (who signs the check, budget threshold, procurement cycle), channel mechanics, and specific case breakdowns explaining *why* a tactic succeeded or failed.
     - *Planning / Strategy / Actionable Guides*: explicit timelines and quantitative milestones (budget, income, legal thresholds, headcount), exact target roles/cities/companies/channels, verbatim scripts or checklists ("who does what, via which channel, judged by what measurable output"), and explicit Plan-B trigger conditions.
   - **Preserve 100% of hard details**: When turning notes, conversations, or research into a PDF, never flatten concrete numbers, named cases, scripts, config flags, edge cases, or caveats into vague summaries.
   - **Calibration examples (正反对比)**:
     - *Reject (假大空)*: `系统要做好缓存治理和监控告警，根据业务场景灵活选型，提升整体稳定性。`
     - *Accept (有具体)*: `热点键（QPS > 5{,}000）必须在回源前加互斥锁（Redis SET NX EX 3s），单键体积控制在 10\,KB 内；当读超时 > 80\,ms 连续 10 秒触发熔断降级，避免流量打垮主库。`
     - *Reject (假大空)*: `To B 获客要建立多渠道生态，强化内容营销与渠道合作，打造差异化竞争力。`
     - *Accept (有具体)*: `客单价 3--10 万元的标准化 SaaS 不适合自建直销团队（单人年综合成本约 25 万元，需年签 8 单才打平）；应切 25\%--35\% 首年分润给区域 ISV，并用 15 篇带真实行业词的对比评测页承接自然线索。`
   - **Prose hygiene**: Strip AI-flavor buzzwords, empty modifiers (`深度/全面/极致/显著提升`, `delve/comprehensive/seamlessly/robust`), and fake parallelisms in both English and Chinese prose.
2. **Rich Layout Variety, Zero Visual Noise (排版丰富但克制通透、不抢读者标注)**:
   - **Keep the canvas clean and annotation-friendly**: Never wrap pages in heavy dark headers, loud saturated boxes, thick borders, or drop shadows that drown out the reader's own highlights, underlines, or drawn boxes in Zotero/PDF viewers.
   - **Vary structure thoughtfully across pages**: Pair the clean editorial masthead (`\makestudyheader`) with `leadbox` / `summarybox`, Economist-style `metricgrid` KPI strips, `comparegrid` two-column comparisons, `studytable` light-header zebra tables, quiet left-bar callouts (`conceptbox`, `insightbox`, `pitfallbox`, `formulabox`), open `steplist` workflows, `codeblock` listings, and clean frameless vector figures.
   - **Use modern diagrams and charts proactively where they sharpen comprehension**: Include crisp, calm vector SVG diagrams for architectures, state machines, protocols, data flows, and lock/memory topologies—and clean vector data charts (horizontal bars, grouped bars, trend lines, breakdowns) whenever comparing benchmarks, latencies, or unit economics.
3. **Zero Pedagogical Coaching or Meta-Commentary**:
   - Never include reader-coaching phrases or self-referential filler such as `(TL;DR)`, `先抓主干，再看细节`, `务必背熟`, `读图要点：`, `合上正文口述验证`, `Read Before Deep Dive`, or `A concise study guide demonstrating...`.
   - Every heading, card title, eyebrow category, subtitle, and figure caption must state **pure domain substance** directly from an expert perspective.
4. **Progressive Non-Repetition**:
   - Lead with conclusions, mechanisms, concrete metrics, trade-offs, and failure modes. Every section, table, and diagram must introduce new granularity—never repeat the exact same takeaway verbatim across summary blocks, body prose, and captions.

## Assets & Structure

- LaTeX style package: [print-study.sty](./templates/print-study.sty)
- Starter `.tex` skeletons: [document-template.tex](./templates/document-template.tex) (English) and [document-template-zh.tex](./templates/document-template-zh.tex) (Chinese)
- Build & visual-QA script: [build_pdf.py](./scripts/build_pdf.py)
- Modern diagram & chart visual spec: [diagram-spec.md](./references/diagram-spec.md)
- Component & typography reference: [typography-and-components.md](./references/typography-and-components.md)
- Reference examples: [sample-study-note.tex](./examples/sample-study-note.tex) (bilingual technical monograph with masthead, KPI strip, modern SVG diagrams, zebra table, code block, and stepper), [sample-plain-prose.tex](./examples/sample-plain-prose.tex) (concise Chinese engineering guide with comparison columns & checklist), and [sample-en-margin.tex](./examples/sample-en-margin.tex) (English monograph in `[margin,en]` sidenote layout)

## Layout & Language Options

Pass options to `\usepackage[...]{print-study}`:

| Option | Purpose | When to Use |
| :--- | :--- | :--- |
| `study` *(default)* | Balanced single-column editorial layout (`168mm` body; `21mm` L/R, `19mm` T/B, comfortable `1.42/1.30` leading) | Default for monographs, research reports, technical specs, and guides |
| `compact` | High-density single-column layout (`178mm` body; `16mm` L/R, `17mm` T/B, `1.36/1.24` leading) | Information-dense reference briefs and multi-table comparisons |
| `margin` | Wide-margin Tufte sidenote layout (`135mm` body + `58mm` right note column) | Analytical essays and monographs with `\sidenote` commentary alongside prose |
| `twocol` | 2-column executive layout (`15mm` margins, `7mm` column gutter) | Compact multi-topic cheat sheets and executive summaries |
| `zh` *(default)* | Chinese or CJK-primary bilingual (`1.42` study / `1.36` compact leading, `图/表/代码`) | Chinese content with English technical terms |
| `en` | English-primary (`1.30` study / `1.24` compact leading, hyphenation, `Figure/Table/Listing`; CJK still supported) | English or English-primary technical documents |

Combine freely, e.g. `\usepackage[study,zh]{print-study}` or `\usepackage[margin,en]{print-study}`.

## End-to-End Workflow

> **Composable workflow:** For technical monographs, RFCs, or post-mortems, apply `tech-narrative` (when available) first to lock the causal structure and quantitative substance. Then use `print-study-pdf` below to typeset a clean, richly structured digital A4 PDF without losing any concrete detail.

### Step 1: Concrete Fact Inventory & Visual Architecture Plan (Before Writing `.tex`)
1. **Inventory All Concrete Details First**: List every hard fact, number, threshold, named product/company/tool, config/command/SQL, verbatim script, real example, edge case, and failure mode from the source material. Preserve 100% of concrete substance.
2. **Audit Out Hollow Paragraphs**: Check every planned section against the **Subject-Swap Test**—enrich abstract passages with hard specifics or cut them.
3. **Plan Clean Visual Rhythm**: Map each content type to its highest-clarity, low-noise visual structure:
   - *Document opener*: `\makestudyheader` (clean white masthead with optional `\studycategory` + `\studysubtitle` + `\studymeta`) + `leadbox` or `summarybox`.
   - *Headline numbers & benchmarks*: `metricgrid` (2–4 Economist-style top-rule KPI columns) or a clean vector data chart.
   - *System architecture, protocols, state flows, quantitative comparisons*: standalone modern vector `.svg` diagram or chart.
   - *Two-way option / before-after / trade-off comparisons*: `comparegrid` side-by-side columns.
   - *Multi-dimensional structured matrices*: `studytable` with light-slate header (`\rowcolor{psTableHeader}` + `\thcell{...}`) and subtle zebra rows.
   - *Deep mechanisms, trade-offs, constraints, formulas*: quiet left-bar `conceptbox`, `insightbox`, `pitfallbox`, `formulabox`, `pullquote`.
   - *Sequential procedures, diagnostic paths, checklists*: open `steplist` numbered steps.
   - *Code, SQL, CLI, configs*: `codeblock` light-header syntax-highlighted block (or `lstlisting`).

### Step 2: Author Crisp, Modern Vector Diagrams & Data Charts
Read [diagram-spec.md](./references/diagram-spec.md) before authoring any diagram or chart:
- Place standalone `.svg` files in `figures/` alongside the `.tex` file.
- Populate every diagram and chart with real identifiers, concrete numbers/thresholds, and explicit state/branch labels—never abstract buzzword boxes (`核心引擎` / `智能中台`).
- Keep diagrams **clean, modern, and calm**: pure white canvas, crisp `1px` `#D5DCE6` rounded frames (`rx="6"`–`8"`), soft light-slate header strips (`#F1F5F9` with bold dark title — no heavy dark banners), quiet harmonious pastel tints, smooth Bezier/rounded-elbow routing, generous padding, and direct data labels.
- For quantitative datasets (latency bars, benchmark trends, market share, cost breakdown), author either clean vector SVG charts or export vector `.svg`/`.pdf` from plotting tools (`mint`, Matplotlib, ggplot2) matched to the document palette.
- `build_pdf.py` converts `figures/*.svg` -> `figures/*.pdf` via `rsvg-convert -f pdf` (with automatic `cairosvg` fallback). Embed framelessly with `\studyfigure[0.98\linewidth]{figures/fig1.pdf}{Objective figure caption\label{fig:arch}}` (placing `\label` inside the caption brace).

### Step 3: Write the `.tex` Document
- Follow [document-template.tex](./templates/document-template.tex) (or [document-template-zh.tex](./templates/document-template-zh.tex) for Chinese) and [typography-and-components.md](./references/typography-and-components.md).
- Keep working `.tex` and `.svg` files in a temporary/build directory (e.g. `/tmp/print-study-<slug>/`) unless the user explicitly asks to retain sources in the workspace.

### Step 4: Compile & Export (With Color Visual QA)
Verify the local toolchain if running on a new host (`python3 <skill-dir>/scripts/build_pdf.py --check-env`). Then compile and export color previews:

```bash
python3 <skill-dir>/scripts/build_pdf.py \
  /tmp/print-study-<slug>/note.tex \
  -o "./<semantic-name>.pdf" \
  --preview-dir /tmp/print-study-qa
```

### Step 5: Mandatory Content Audit & Visual QA Before Delivery
`build_pdf.py` automatically runs a **PDF Preflight** check verifying A4 dimensions (`595.28 x 841.89 pts`) and 100% embedded fonts with `ToUnicode` mappings (when `pdfinfo`/`pdffonts` are installed). Always inspect **every** rendered `page-*.png` using `read_file`:
1. **Concreteness & anti-fluff gate (内容必须有细节、无假大空)**: Scan every page for generic slogans, AI-flavor buzzwords (`赋能/抓手/闭环/体系/全面提升`), unanchored advice without exact steps/metrics/thresholds, or dropped facts. Rewrite `.tex` and recompile if any section feels hollow.
2. **Annotation-friendly visual restraint**: Verify the page stays clean, airy, and readable without heavy dark blocks, loud rainbow boxes, or distracting clutter—reader highlights and drawn boxes should remain effortlessly visible anywhere on the page.
3. **Diagram & chart craft**: Confirm zero text clipping or overlap in SVGs, generous padding inside nodes, clean arrow routing, calm modern color harmony, and crisp contrast.
4. **Layout integrity**: Check for overfull lines, awkward page breaks (no orphan headings, split step items, or detached captions), and balanced page rhythm.
5. **Bilingual typography**: Confirm balanced CJK/Latin baseline, crisp Bold Sans headings, proper English hyphenation, sharp math symbols, and clean monospace alignment.
