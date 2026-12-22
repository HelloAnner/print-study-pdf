---
name: print-study-pdf
description: >-
  Generate polished, publication-grade A4 digital PDFs modeled on Anthropic
  Engineering's monograph style using LaTeX (KOMA-Script + Tectonic/XeLaTeX)
  and warm-stone vector SVG diagrams & charts (composable with `diagram`).
  Defaults to natural, direct Chinese prose—strictly banning AI-flavor clichés
  and English-to-Chinese translationese (拒绝 AI 味和翻译腔)—paired with
  Chinese SVG diagrams (keeping standard English technical terms intact).
  Switches BOTH PDF prose and SVG diagrams to English ONLY when the user
  explicitly asks for English (e.g., `use english`), using plain, precise,
  easy-to-read English with exact technical terms. Diagram language always
  matches the PDF language. Built purely for high-DPI screen reading and
  effortless reader annotation (Zotero/PDF highlights & drawn boxes): pure
  gallery-white canvas, zero noisy callout boxes or dark banners, crisp
  serif/sans typography, and warm-stone storytelling diagrams following a
  6-stage engineering-narrative arc.
---

# Editorial Research & Engineering PDF (`print-study-pdf`)

Create **clean, calm, visually captivating A4 digital PDFs** modeled on **Anthropic Engineering's long-form monograph aesthetic**, built with **KOMA-Script (`scrartcl`) + Tectonic / XeLaTeX** and **warm-stone storytelling vector SVG graphics** (whose language always matches the PDF), designed exclusively for high-resolution screen reading and effortless personal annotation (Zotero Reader, tablets, desktop PDF viewers).

## Signature Aesthetic & Language Rules

1. **Default Chinese PDF (Prose + Diagrams); English Only on Explicit `use english`**
   - **Rule: diagram language ALWAYS matches the PDF language.**
   - **Default mode (`\usepackage[study]{print-study}` — Chinese prose + Chinese SVG figures)**:
     - Unless the user explicitly asks for English, write the PDF title, headings, prose, lists, tables, **SVG diagram labels**, and figure captions in **natural, crisp, direct Chinese**, keeping standard English technical terms, identifiers, commands, and units verbatim (`ReadView`, `WAL`, `Next-Key Lock`, `P99`, `16 KB`, `binlog_format = ROW`).
   - **Explicit English mode (`use english` → `\usepackage[en,study]{print-study}`)**:
     - Switch the PDF to English **only when the user explicitly requests English** (e.g., `use english`, `用英文写 PDF`, `英文版`).
     - In `[en]` mode, **both the PDF prose and all SVG diagrams** are pure English (zero Chinese anywhere) and default to **plain, direct, easy-to-read English**: keep technical terms exact while using common everyday verbs (`use`, `fix`, `cause`, `split`, `drop`, `check`, `show`—never ornate GRE words like `utilize`, `remediate`, `precipitate`, `bifurcate`, `elucidate`) and short active sentences (~12–22 words).

2. **Chinese Prose Anti-AI-Flavor & Anti-Translationese Gate (中文去 AI 味、去翻译腔铁律)**
   - **Zero AI-flavor filler**: Never write「综上所述」「总而言之」「值得注意的是」「不仅如此」「此外，需要强调的是」「显而易见」「从本质上讲」「犹如一把双刃剑」「在当今快速发展的……背景下」「让我们深入探讨」「不可或缺」「赋能」「抓手」「闭环」「打通」「全面提升」「显著优化」「核心引擎」.
   - **Zero translationese (严禁翻译腔)**:
     - Cut English-syntax calques: no「当……的时候」「通过……的方式」「被……所……」「进行了一个……的操作」「提供了……的能力」「具有……的特性」「做出……的决定」「作为一个……」「这导致了……的发生」「在……方面表现出……」.
     - Cut stacked「的」chains (e.g.,「基于……的用于……的……机制」)—break them into two crisp clauses with concrete verbs.
   - **Target Chinese voice**: Write like a senior systems engineer walking a sharp peer through a production breakdown—short sentences, concrete grammatical subjects (`InnoDB`、`Purge 线程`、`Next-Key 锁`, not vague「系统」or「它」), direct active verbs (`卡死`、`回表`、`加锁`、`腰斩`、`退化为全表扫描`), hard facts first, natural mixed English tech terms without awkward literal translation.

3. **Pure Gallery-White Canvas — Built for Zotero Highlighting & Box-Drawing**
   - **Zero noisy callout boxes, zero heavy dark banners, zero drop shadows on prose, and zero rainbow card clutter.**
   - Over 95% of every page stays pure white with crisp deep-charcoal serif prose (`Songti SC` / `Noto Serif CJK SC` + `Charter`, `#14171F`) and clean sans headings (`PingFang SC` / `Noto Sans CJK SC` + `Helvetica Neue`) so the reader's own yellow/green/pink highlights, underlines, and hand-drawn annotation boxes stand out with 100% clarity.
   - Visual rhythm comes from **clean editorial typography** (crisp masthead, left-ruled opening `leadbox`, numbered sections with two-tone hairlines, bold run-in thesis paragraphs, clean square-bullet lists, subtle zebra tables) paired tightly with **high-craft warm-stone storytelling diagrams & charts**.

4. **Warm-Stone Editorial Storytelling Diagrams & Charts (Language-Matched, Unified with `diagram`)**
   - Every figure sits inside a signature **Warm Stone gallery mat (`#E8E5DC`)** framing a **spacious Cream-White rounded stage (`#FAF9F5`, `rx="14"`)**, using warm oatmeal sub-panels (`#EAE7DF`), muted putty dot-grid backdrops (`#D6D2C7`), and calm organic accents: **Forest Emerald (`#1B7F5C`)**, **Terracotta Crimson (`#B83B35` / `#C85A3E`)**, **Soft Sky Blue (`#3B76B8`)**, and **Editorial Lavender (`#6D4DC7`)**.
   - **Diagram labels match the PDF language**: concise, natural Chinese + standard English tech terms in default Chinese PDFs; short, simple, precise English in `[en]` PDFs (`use english`). Always carry concrete numbers, failure callouts, and direct value annotations—never abstract buzzwords.
   - See [diagram-spec.md](./references/diagram-spec.md) (and the standalone `diagram` skill) for all **6 signature visual archetypes**: annotated pipelines with failure lollipops, two-tier context strip + annotated time-series charts, state-space dot-grid matrices, parallel tracks + diff zoom, nested feedback loops with dim-and-focus progression, and small-multiples sparklines / terracotta bar charts.

---

## Narrative Logic & Editorial Discipline (Anthropic Engineering Playbook)

Every generated PDF must read like a **real senior engineer's monograph or first-principles technical breakdown**—never like a bulleted cram sheet, an AI summary, or a vague consulting deck.

### 1. Six-Stage Narrative Arc (Follow This Flow for Any Topic)
1. **Mental Model Hook → Real Tension → Upfront Outcome (Opening)**:
   - Open with an intuitive mental model or physical asymmetry (e.g., *顺序扫描 vs 随机回表*, *generator–verifier gap*), immediately flip it to expose the live-system tension, anchor the real-world stakes with hard numbers, and state the exact measurable payoff upfront.
2. **Causal Problem Escalation — Why the Obvious Fix Failed First (`01`–`02`)**:
   - Never jump straight to the final design. First explain why the old approach made sense originally, then show honestly why the **textbook or incremental fix broke down** (quantified costs, boundary crossings, coverage math—backed by a parallel-track or dot-grid diagram). Make the core insight feel *inevitable*.
3. **Mechanism Decomposition (`02`–`03`)**:
   - Break the solution into 2–3 clear mechanisms with concrete names (e.g., *ReadView 复用粒度* + *按索引形态触发的锁降级*). Immediately show *how* each mechanism works using exact fields, byte offsets, SQL traces, or state transitions.
4. **Unifying Systems Model + Progressive Zoom-In (`03`)**:
   - Pull the moving parts into one spatial mental model (multi-timescale loops or layered pipeline). Pair key subsections with focused diagrams (reusing the same visual frame while dimming inactive parts).
5. **Honest Metrics, Messy Curves & Failure Boundaries**:
   - Show the real, unvarnished trajectory—initial low baseline, intermediate dips, regressions caused by your own changes, and explicit conditions where the design fails or stops paying off.
6. **Distilled Transferable Principles (`04` Closing)**:
   - Close with 3–5 **bold run-in thesis paragraphs** (`\textbf{盯紧你要改的那条热路径，别被集群平均指标糊弄。} ...`), each stating a sharp, testable engineering judgment backed directly by concrete evidence from earlier sections.

### 2. Concrete Substance & Anti-Fluff Gate
- **Run the Subject-Swap Test (换主语测试)**: if a sentence still sounds "true" after swapping out the system, database, or service for a completely different one, anchor it with hard specifics or delete it.
- **Anchor every claim**: include exact module/API/config names, real parameters & units (`16\,KB`, `TTL 30--60\,s`, `P99 > 180\,ms`, `70% less CPU`, `15{,}000 TPS`), concrete bug examples, state traces, and quantitative switching thresholds.
- **Preserve 100% of hard details** from source notes or conversations—never flatten concrete numbers, named cases, scripts, or edge cases into generic summaries.
- **Zero coaching filler**: Never write `(TL;DR)`, `阅读指南`, `必背要点`, or `本文将带你深入了解……`. Every title, paragraph, and caption speaks directly from an expert author's voice.

---

## Assets & Structure

- LaTeX style package: [print-study.sty](./templates/print-study.sty) (`zh` default, `[en]` opt-in)
- Starter `.tex` skeletons:
  - Default Chinese: [document-template.tex](./templates/document-template.tex) (`[study]`)
  - Explicit English (`use english`): [document-template-en.tex](./templates/document-template-en.tex) (`[en,study]`)
- Build & visual-QA script: [build_pdf.py](./scripts/build_pdf.py)
- Warm-stone diagram & chart spec: [diagram-spec.md](./references/diagram-spec.md)
- Component & typography reference: [typography-and-components.md](./references/typography-and-components.md)
- Reference examples:
  - [sample-study-note.tex](./examples/sample-study-note.tex) — Flagship default Chinese monograph (`[study]`) paired with 3 plain-English warm-stone SVG figures
  - [sample-en-margin.tex](./examples/sample-en-margin.tex) — Explicit English monograph (`[en,margin]`) in Tufte sidenote layout

## Layout & Language Options

Pass options to `\usepackage[...]{print-study}`:

| Option | Purpose | When to Use |
| :--- | :--- | :--- |
| `study` *(default)* | Balanced single-column editorial layout (`164mm` body; `23mm` L/R, `20mm` T/B) | Default for monographs, architecture breakdowns, and deep Zotero annotation |
| `compact` | Higher-density single-column layout (`176mm` body; `17mm` L/R, `18mm` T/B) | Dense technical specs and multi-table comparisons |
| `margin` | Wide-margin Tufte sidenote layout (`135mm` body + `58mm` right note column) | Essays with explicit `\sidenote` commentary alongside prose |
| `twocol` | 2-column executive layout (`15mm` margins, `7mm` gutter) | Compact multi-topic reference briefs |
| `zh` *(default)* | Chinese prose (`xeCJK`, `图`/`表` labels) + Chinese SVG figures | **Always use by default** unless user says `use english` |
| `en` | Pure English prose (`Figure`/`Table` labels) + English SVG figures | **Use ONLY when user explicitly specifies `use english`** |

---

## End-to-End Workflow

> **Composable workflow:** Pair with `tech-narrative` (for causal structure & concrete substance) and `diagram` (for unified Warm-Stone SVG/PNG diagrams and charts) before typesetting the final editorial A4 PDF below.

### Step 1: Confirm Language, Concrete Fact Inventory & Blueprint (Before Writing `.tex`)
1. **Confirm Language Mode**: Default to **Chinese prose + Chinese SVG figures** (`\usepackage[study]{print-study}`). Switch **both prose and SVG figures** to **plain English** (`\usepackage[en,study]{print-study}`) **only** if the user explicitly requested `use english` / 英文版.
2. **Inventory All Concrete Details**: List every hard fact, number, threshold, named system/tool/company, bug example, config/SQL, and failure mode from the source material—zero loss of concrete detail.
3. **Structure the 6-Stage Arc**: Map the material into 3–5 clear sections (`\section`), progressing from mental model & problem escalation → why naive fixes fail → mechanism decomposition → unifying model → honest outcomes & distilled judgments.
4. **Plan 2–4 Purposeful Warm-Stone Figures**: Match each key turning point to one of the 6 archetypes in [diagram-spec.md](./references/diagram-spec.md) / `diagram`.
5. **Keep Prose Box-Free**: Do **not** wrap sections in colored boxes, KPI card strips, or shaded callouts in the default monograph style—let crisp serif prose, bold run-in lead sentences, clean editorial lists, and warm-stone diagrams carry the visual rhythm.

### Step 2: Author Warm-Stone SVG Diagrams & Charts (Same Language as PDF)
Follow `diagram` and [diagram-spec.md](./references/diagram-spec.md):
- Place standalone `.svg` files in `figures/` alongside the `.tex` file.
- Use the exact warm-stone visual system: `#E8E5DC` outer mat → `#FAF9F5` rounded inner stage (`rx="14"`) → `#EAE7DF` oatmeal sub-zones → organic muted accents (`#1B7F5C` emerald, `#B83B35`/`#C85A3E` terracotta, `#3B76B8` sky blue, `#6D4DC7` lavender).
- Keep SVG labels in the **same language as the PDF** (concise Chinese + standard English tech terms by default; short, simple, precise English in `[en]` mode) with real concrete examples and direct numeric callouts.
- Embed via `\studyfigure[0.97\linewidth]{figures/fig1.pdf}{中文说明文字。\label{fig:1}}` (or plain-English caption in `[en]` mode). `build_pdf.py` automatically converts `figures/*.svg` → `figures/*.pdf` via `rsvg-convert -f pdf`.

### Step 3: Write the `.tex` Document
- Use [document-template.tex](./templates/document-template.tex) (Chinese default) or [document-template-en.tex](./templates/document-template-en.tex) (only on `use english`), following [typography-and-components.md](./references/typography-and-components.md).
- Run an internal **de-AI & de-translationese pass** on Chinese prose (or a plain-English pass in `[en]` mode) before compiling.
- Keep working `.tex` and `.svg` files in a temporary directory (e.g., `/tmp/print-study-<slug>/`) unless the user asks to save sources in the workspace.

### Step 4: Compile & Export Color Previews
Verify the toolchain on a new host if needed (`python3 <skill-dir>/scripts/build_pdf.py --check-env`), then build and export PNGs:

```bash
python3 <skill-dir>/scripts/build_pdf.py \
  /tmp/print-study-<slug>/monograph.tex \
  -o "./<semantic-name>.pdf" \
  --preview-dir /tmp/print-study-qa
```

### Step 5: Mandatory Visual QA & Prose Audit Before Delivery
Always inspect **every** rendered `page-*.png` with `read_file`:
1. **Language & voice gate**:
   - Default (Chinese): confirm crisp, natural Chinese prose AND Chinese SVG diagram labels (standard English tech terms intact), with **zero AI clichés and zero translationese**.
   - Explicit `use english` (`[en]`): confirm zero stray Chinese characters in both prose and SVGs, AND plain, simple, accurate English throughout.
2. **Concreteness & narrative logic**: Does the piece open with a real mental model and concrete stakes, explain why naive approaches fail, show real numbers/bugs, and close with testable principles?
3. **Annotation clarity**: Pure gallery-white canvas, crisp serif prose, zero distracting boxes or heavy dark fills competing with reader highlights.
4. **Warm-stone diagram craft**: Confirm warm-stone mat (`#E8E5DC`) + cream stage (`#FAF9F5`) alignment, zero clipped or overlapping labels, generous internal padding, and clean arrow routing.
5. **Layout & pagination integrity**: No orphan headings, no awkward half-empty pages, no overfull lines, balanced CJK/Latin spacing, and clean `1/N` pagination.

### Step 6: Archive PDF & Native Sources to Zotero (`zmind` Provenance Loop)
Always archive both the compiled PDF **and** its native LaTeX + SVG sources (`~/Zotero/mind-sources/`, indexed by `~/Zotero/mind-sources/index.json`) via `zmind` so future updates can edit the original `.tex` and `figures/*.svg` directly without rewriting from scratch:

```bash
# On the Zotero host (1001): import PDF and archive native .tex + figures/*.svg in one command
zmind item import "./<semantic-name>.pdf" \
  --collection "<target-collection>" \
  --title "<document-title>" \
  --source-dir "/tmp/print-study-<slug>"

# On a remote build machine (e.g. 1002/1003 -> 1001 over SSH):
# MUST transfer BOTH the compiled PDF and its native .tex + figures/*.svg directory together!
scp -r /tmp/print-study-<slug> 1001:/tmp/pdf-incoming-<slug>
scp "./<semantic-name>.pdf" "1001:/tmp/pdf-incoming-<slug>/<semantic-name>.pdf"
ssh 1001 '~/bin/zmind item import "/tmp/pdf-incoming-<slug>/<semantic-name>.pdf" \
  --collection "<target-collection>" \
  --title "<document-title>" \
  --source-dir "/tmp/pdf-incoming-<slug>" && rm -rf "/tmp/pdf-incoming-<slug>"'
```

When asked to **update or revise an existing PDF** in Zotero:
1. **Check provenance first** (`zmind source get [key]` / `zmind context` / `zmind item get [key]`, or over SSH `ssh 1001 '~/bin/zmind --json source get <key>'`) to see if native `.tex` + `figures/*.svg` exist in `~/Zotero/mind-sources/`.
2. **Fork / pull native sources**:
   - Local (`1001`): `zmind source fork [key]` copies the original `.tex` + `figures/*.svg` into a fresh work directory and prints exact compile & `v2`/`v3` import commands.
   - Remote (`1002`/`1003`): pull `absSourceDir` from `1001` via `scp -r "1001:<absSourceDir>" /tmp/print-study-rev-<slug>/` and edit locally before recompiling.
3. **Edit incrementally, recompile, visual-QA, and import as a new version** (`--based-on <oldKey>` + `--source-dir <workDir>` + `v2`/`v3` title) — never overwrite the historical PDF or its archived source version.
