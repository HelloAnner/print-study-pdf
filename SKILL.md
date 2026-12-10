---
name: print-study-pdf
description: >-
  Generate refined, substance-first, typography-led A4 study, technical,
  research, and planning PDFs using a custom LaTeX (KOMA-Script + Tectonic)
  template. Enforces concrete, detail-dense writing backed by real numbers,
  named cases, exact configs/steps, and verifiable trade-offs—strictly banning
  vague generalities and hollow platitudes (严禁泛泛而谈与假大空). Achieves rich
  editorial hierarchy through crisp serif/sans/mono font contrast, clean
  three-line tables, inline keyterm anchors, and disciplined whitespace without
  flashy boxes. Diagrams are strictly optional. Prints cleanly on B&W laser
  printers and supports Chinese/bilingual and English typesetting.
---

# Print-Ready Editorial Study PDF (`print-study-pdf`)

Create clean, restrained, typography-first A4 PDFs built on **KOMA-Script (`scrartcl`) + Tectonic (XeTeX)**, with optional vector SVG-to-PDF diagrams only when genuinely needed.

Design philosophy synthesizes:
- **MIT Academic Handout & Monograph Aesthetic**: think MIT lecture notes (e.g., 6.824 / 6.006), MIT Press monographs, and Butterick's *Practical Typography*—authoritative, calm, razor-sharp typography on clean white paper. Avoid heavy colored boxes and filler diagrams, yet never settle for flat, monotonous "wall of text" pages. Build rich visual hierarchy and reading rhythm purely through **typographic craft**: serif body vs. crisp sans headings, `\keyterm` scan anchors, `\codeinline` monospace accents, varied structural rhythm (abstract/lead-in paragraphs, `\subsection`/`\paragraph` run-in headings, `description` definition lists, `enumerate` derivations, clean `booktabs` three-line tables, display equations, footnotes/sidenotes), and precise micro-typography (CJK-Latin spacing, thin unit spaces `\,`, optical margins, and proximity-based vertical spacing).
- **KOMA-Script & Butterick's Practical Typography**: disciplined spacing, crisp hairline rules, clean visual hierarchy, zero decorative noise.
- **Restrained Ink & Print-First Palette**: rely primarily on crisp dark ink on white paper, using subtle accents (**Oxford Navy `#16325B`**, **Deep Teal `#165B63`**, **Deep Rust `#8F301B`**) sparingly only where hierarchy truly benefits. Wash tints stay light (`90%–93%`), hairlines `>= 0.5pt` at `#94A3B8`, **zero large solid dark/black ink blocks**, and 100% clarity in B&W laser printing.
- **Cross-platform bilingual Chinese & English excellence**: automatic font fallback chains across macOS, Linux, and Windows (`Charter` / `Source Serif 4` / `Noto Serif` / `TeX Gyre Termes` + `Noto Serif CJK SC` / `Songti SC` / `FandolSong` for body prose; `Helvetica Neue` / `Inter` / `Noto Sans` + `Noto Sans CJK SC` / `STHeiti` / `FandolHei` for headings; `STIX Two Math` / `Latin Modern Math` for equations; `Maple Mono NF CN` / `JetBrains Mono` / `DejaVu Sans Mono` for aligned code).

## Editorial Discipline (Strict Rules)

Every generated PDF must read like a **serious technical monograph, field-grade research report, or actionable practitioner handbook**—never like a cram sheet, a decorated blog post, or an abstract consulting slide deck:

1. **Concrete Substance & Detail Depth (有细节、有具体，严禁假大空)** — *Non-negotiable priority*:
   - **Ban hollow abstractions & universal platitudes (严禁假大空与正确废话)**: Never write empty slogans, consulting jargon (`赋能`, `抓手`, `闭环`, `打通`, `生态`, `矩阵`, `系统性提升`, `全面优化`, `构建核心壁垒`, `把握趋势红利`, `加强风控`, `因地制宜`), or generic textbook principles. Run the **Subject-Swap Test (换主语测试)**: if a sentence still sounds "true" after swapping out the system, company, product, or person for a completely different one, it is empty fluff—either anchor it with hard specifics or delete it.
   - **Anchor every core claim with concrete specifics (每一核心论断必须落到具体锚点)**:
     - *Technical / Engineering*: exact module/API/config names, real parameters & units (`16\,KB`, `TTL 30--60\,s`, `P99 180\,ms \to 2\,ms`, `> 15k TPS`), decisive code/SQL/CLI snippets (8–20 lines), state traces, exact error codes, and failure boundaries.
     - *Business / Market / Product Research*: named companies, competitors, and products; concrete pricing tiers, cost structures, unit economics (CAC/LTV/gross margin), conversion/retention figures, buyer personas (who signs the check, budget threshold, procurement cycle), channel mechanics, and specific case breakdowns explaining *why* a tactic succeeded or failed.
     - *Planning / Strategy / Actionable Guides*: explicit timelines and quantitative milestones (budget, income, visa/legal thresholds, headcount), exact target roles/cities/companies/channels, verbatim scripts or checklists ("who does what, via which channel, judged by what measurable output"), and explicit Plan-B trigger conditions.
   - **Restraint cuts fluff, NEVER details (克制的是废话，绝不是细节)**: Clean typography does **not** mean flattening rich material into shallow one-line summaries. When converting a conversation, research notes, or multi-step plan into a PDF, preserve **100%** of concrete numbers, named cases, scripts, config flags, edge cases, and caveats.
   - **Calibration examples (正反对比)**:
     - *Reject (假大空)*: `系统要做好缓存治理和监控告警，根据业务场景灵活选型，提升整体稳定性。`
     - *Accept (有具体)*: `热点键（QPS > 5{,}000）必须在回源前加互斥锁（Redis SET NX EX 3s），单键体积控制在 10\,KB 内；当读超时 > 80\,ms 连续 10 秒触发熔断降级，避免流量打垮主库。`
     - *Reject (假大空)*: `To B 获客要建立多渠道生态，强化内容营销与渠道合作，打造差异化竞争力。`
     - *Accept (有具体)*: `客单价 3--10 万元的标准化 SaaS 不适合自建直销团队（单人年综合成本约 25 万元，需年签 8 单才打平）；应切 25\%--35\% 首年分润给区域 ISV，并用 15 篇带真实行业词的对比评测页承接 GEO/搜索自然线索。`
   - **Prose hygiene**: During drafting/editing, strip AI-flavor buzzwords, empty modifiers (`深度/全面/极致/显著提升`, `delve/comprehensive/seamlessly/robust`), and fake parallelisms in both English and Chinese prose.
2. **Zero Decorative Chrome**:
   - No top-left category pill badges, no version/series/date metadata stamps, no keyword tag rows beneath the title, no branded footer slogans, and no code line numbers (`numbers=none`).
   - Title block is **centered** and contains **only** the title, an optional substantive subtitle, and a crisp bottom rule.
   - Never combine list bullets (`itemize`) with inline number badges (`\badge{01}`); use clean `enumerate` for ordered steps.
   - Keep the **running header** (document title on left, current section on right, subtle hairline) so loose printed A4 sheets stay ordered.
   - Bottom footer contains **only** a minimal `1/N` page counter in the bottom-right corner (`\pagemark/\pageref{LastPage}`).
3. **Zero Pedagogical Coaching or Meta-Commentary**:
   - Never include reader-coaching phrases or self-referential filler such as `(TL;DR)`, `先抓主干，再看细节`, `务必背熟`, `读图要点：`, `合上正文口述验证`, `Read Before Deep Dive`, `A concise study guide demonstrating...`, or handwritten quiz/checkbox sections.
   - Every heading, box title, subtitle, and figure caption must state **pure domain substance** directly from an expert perspective.
4. **Refined & Rich Typography, Fewer Diagrams, Fewer Boxes**:
   - **Make pure text visually rich and effortless to scan.** Never dump a flat wall of uniform paragraphs. Vary text presentation deliberately using typographic tools: a crisp lead-in paragraph after the title, distinct `\section` / `\subsection` / `\paragraph` (run-in bold heading) levels, `\keyterm{...}` scan anchors for key concepts, `\codeinline{...}` for identifiers/metrics, `description` lists for term definitions, `enumerate` for causal/ordered steps, clean `booktabs` three-line tables for multi-dimensional comparisons, and subtle footnotes or clean indented quotes where helpful.
   - **Diagrams are strictly optional (less is more).** Never add a diagram just to fill whitespace or "make the page look richer." Include a vector diagram **only** when a multi-node topology, state transition, or architectural boundary truly cannot be explained cleanly in prose (usually 0 or 1 diagram).
   - **Avoid box fatigue and flashy pages.** Use `summarybox` / `conceptbox` / `pitfallbox` sparingly—never stack multiple colored boxes on every page. Let crisp typography, subtle hairlines, and balanced whitespace carry the aesthetic so printed pages look like a finely typeset book, not a noisy poster.
5. **Progressive Non-Repetition**:
   - Lead with conclusions, mechanisms, concrete metrics, trade-offs, and failure modes. Every section must introduce new granularity—never repeat the same takeaway across lead-in prose, callout boxes, tables, and captions.

## Assets & Structure

- LaTeX style package: [print-study.sty](./templates/print-study.sty)
- Starter `.tex` skeletons: [document-template.tex](./templates/document-template.tex) (English default) and [document-template-zh.tex](./templates/document-template-zh.tex) (Chinese default)
- Build & visual-QA script (color + B&W simulation): [build_pdf.py](./scripts/build_pdf.py)
- Diagram visual spec: [diagram-spec.md](./references/diagram-spec.md)
- Component & typography reference: [typography-and-components.md](./references/typography-and-components.md)
- Reference examples: [sample-plain-prose.tex](./examples/sample-plain-prose.tex) (default text-first, zero-box/zero-diagram style), [sample-study-note.tex](./examples/sample-study-note.tex) (longer technical doc with 1 optional diagram), and [sample-en-margin.tex](./examples/sample-en-margin.tex) (`[margin,en]`)

## Layout & Language Options

Pass options to `\usepackage[...]{print-study}`:

| Option | Purpose | When to Use |
| :--- | :--- | :--- |
| `study` *(default)* | Symmetric centered print layout (`166mm` body; `22mm` L/R, `20/19mm` T/B, breathable `1.40/1.28` leading) | Default for paper study: balanced proportions, comfortable margins on both sides for marking/annotation, zero awkward asymmetry |
| `compact` | Maximum-density layout (`176mm` body; `18mm` left, `16mm` right, `1.34/1.22` leading) | Ultra-dense reference handouts maximizing content per sheet |
| `margin` | Asymmetric Tufte sidenote layout (`135mm` body + `58mm` right margin) | Documents with explicit printed `\sidenote` commentary column |
| `twocol` | Ultra-dense 2-column layout (`14mm` printer-safe margins) | Compact multi-topic reference sheets |
| `twoside` | Duplex binding gutter (`inner=24mm, outer=20mm` in `study`) + mirrored headers/footers | Multi-page documents for double-sided printing & binding |
| `zh` *(default)* | Chinese or CJK-primary bilingual (`1.40` study / `1.34` compact leading, `图/表/代码`) | Chinese content with English technical terms |
| `en` | English-primary (`1.28` study / `1.22` compact leading, hyphenation, `Figure/Table/Listing`; CJK still supported) | English or English-primary technical documents |

Combine freely, e.g. `\usepackage[study,twoside,zh]{print-study}` or `\usepackage[study,en]{print-study}`.

## End-to-End Workflow

> **Composable workflow:** For technical monographs, RFCs, or post-mortems, apply `tech-narrative` (when available) first to lock the causal structure and quantitative substance. Then use `print-study-pdf` below to produce the final print-ready A4 PDF without losing any concrete detail.

### Step 1: Concrete Fact Inventory & Content Audit (Before Writing `.tex`)
1. **Inventory All Concrete Details First**: Before opening LaTeX, list every hard fact, number, threshold, named product/company/tool, config/command/SQL, verbatim script, real example, edge case, and failure mode from the conversation or source material. Do **not** summarize these away when moving to `.tex`.
2. **Audit Out Hollow Paragraphs**: Check every planned section against the **Subject-Swap Test**—if a section only states abstract advice or principles without specific numbers, cases, mechanisms, or concrete steps, either enrich it with real specifics or cut it.
3. **Clean Title Block (`\makestudyheader`)**: title + optional objective subtitle + crisp bottom rule.
4. **Body Prose First**: write clean paragraphs and concise headings (`\section` / `\subsection` / `\paragraph`). For short scripts, memos, or Q&A sheets, skip unnecessary section numbering and boxes—let clean typography carry the page.
5. **Boxes & Tables Only When Earned**: use `booktabs` + `tabularx` for genuine side-by-side comparisons filled with concrete values (never vague words like `高/中/低` without numeric or behavioral anchors), and use `summarybox` / `conceptbox` / `pitfallbox` sparingly (not on every section).
6. **Diagrams Are Optional**: omit diagrams by default unless the user asks for one or the topic has a genuinely complex structure that prose alone cannot convey clearly.

### Step 2: Optional Vector Figures (Only When Truly Needed)
Skip this step for text-first documents. If a diagram is genuinely needed, read [diagram-spec.md](./references/diagram-spec.md) before authoring:
- Place standalone `.svg` files in `figures/` alongside the `.tex` file.
- Populate every diagram with real identifiers, concrete numbers/thresholds, and explicit state/branch labels—never generic buzzword boxes (`核心引擎` / `智能中台`).
- Keep diagrams understated and monochrome-friendly: crisp thin strokes, minimal tint washes (`>= 93%` luminance), and **zero large solid dark/black header bars or filled boxes**.
- `build_pdf.py` converts `figures/*.svg` -> `figures/*.pdf` via `rsvg-convert -f pdf` (with automatic `cairosvg` fallback). Embed with `\studyfigure[0.98\linewidth]{figures/fig1.pdf}{Objective figure caption\label{fig:arch}}` (placing `\label` inside the caption brace).

### Step 3: Write the `.tex` Document
- Follow [document-template.tex](./templates/document-template.tex) (or [document-template-zh.tex](./templates/document-template-zh.tex) for Chinese) and [typography-and-components.md](./references/typography-and-components.md).
- Keep working `.tex` and `.svg` files in a temporary/build directory (e.g. `/tmp/print-study-<slug>/`) unless the user explicitly asks to retain sources in the workspace.

### Step 4: Compile & Export (With Dual Color + Grayscale QA)
First verify the local toolchain if running on a new host (`python3 <skill-dir>/scripts/build_pdf.py --check-env`). Then compile and save the final PDF to the path specified by the user or active workspace rules (defaults to `./<stem>.pdf` when `-o` is omitted):

```bash
python3 <skill-dir>/scripts/build_pdf.py \
  /tmp/print-study-<slug>/note.tex \
  -o "./<semantic-name>.pdf" \
  --preview-dir /tmp/print-study-qa \
  --gray-preview
```

### Step 5: Mandatory Content Audit, Print Preflight & Dual Visual QA Before Delivery
`build_pdf.py --gray-preview` automatically runs a **Print Preflight** report verifying exact A4 dimensions (`595.28 x 841.89 pts`), 100% embedded fonts with `ToUnicode` mappings (`emb=yes`, `uni=yes` via `pdffonts` for universal web/built-in viewer compatibility), and per-page grayscale dark-ink coverage (`heavy-dark-blocks=0`). Then inspect rendered `page-*.png` and key `gray-*.png` pages using `read_file`:
1. **Concreteness & anti-fluff gate (内容必须有细节、无假大空)**: Scan every page for generic slogans, AI-flavor buzzwords (`赋能/抓手/闭环/体系/全面提升`), unanchored advice without exact steps/metrics/thresholds, or concrete facts dropped from the source material. If any paragraph reads like empty filler, rewrite `.tex` and recompile before delivering.
2. **Editorial restraint**: zero decorative pills, tag rows, version stamps, footer slogans, or coaching commentary; running header intact and minimal `1/N` page number clean.
3. **Physical print fidelity**: confirm in `gray-*.png` that zero information is lost without color, washes remain clearly distinguishable from white without muddiness, thin lines (`>= 0.5pt`) never break, SVG text stays physically readable (`>= 6.6–7.0pt` printed), and `heavy-dark-blocks=0`.
4. **Layout integrity**: no overfull lines, no clipped SVG text, no orphan headings or detached captions, clean page rhythm, safe staple/binding margins.
5. **Bilingual polish**: balanced CJK/Latin baseline and upright Bold Sans (`Helvetica Neue Bold` + `Noto Sans CJK SC Bold`), proper English hyphenation, crisp math and monospace alignment.
