# `print-study-pdf` — Bilingual Editorial A4 PDF Agent Skill

An [Agent Skill](https://agentskills.io/) that generates **clean, publication-grade, annotation-friendly bilingual A4 digital PDFs** modeled on **Anthropic Engineering's monograph aesthetic**—using **KOMA-Script (`scrartcl`) + Tectonic / XeLaTeX** and **warm-stone storytelling vector SVG diagrams & charts**.

> **Composable workflow:** Pair with [`HelloAnner/tech-narrative`](https://github.com/HelloAnner/tech-narrative) (causal technical narrative) and [`HelloAnner/editorial-diagram`](https://github.com/HelloAnner/editorial-diagram) (shared Warm-Stone SVG & Retina PNG diagrams/charts), then hand off to `print-study-pdf` for bilingual A4 typesetting.

---

## Showcase

<table>
  <tr>
    <th width="50%">Bilingual Masthead &amp; Paired-Block Prose (<code>[study,bilingual]</code>)</th>
    <th width="50%">Warm-Stone Pipeline + Failure Lollipops (Archetype A)</th>
  </tr>
  <tr>
    <td><img src="./assets/preview-bilingual-p1.png" alt="Bilingual masthead with English primary prose and quiet left-bar Chinese companion" /></td>
    <td><img src="./assets/preview-bilingual-pipeline.png" alt="Warm-stone annotated pipeline with crimson failure lollipops and bilingual prose" /></td>
  </tr>
  <tr>
    <th>State-Space Dot-Grid Matrix (Archetype C)</th>
    <th>Two-Tier Context Strip + Time-Series Chart (Archetype B)</th>
  </tr>
  <tr>
    <td><img src="./assets/preview-bilingual-dotgrid.png" alt="Warm-stone state-space dot-grid coverage diagram and bilingual bullet list" /></td>
    <td><img src="./assets/preview-bilingual-timeseries.png" alt="Two-tier pipeline context strip and annotated emerald time-series chart" /></td>
  </tr>
</table>

---

## Key Capabilities

- **Bilingual Paired-Block Reading Architecture (Default `[study,bilingual]`)**:
  - Crisp **English primary prose** (`Charter` / `Source Serif 4`, deep charcoal) sits directly on a pure gallery-white canvas, paired immediately underneath with a **quiet Chinese companion translation** (`Songti SC` / `Noto Serif CJK SC`, muted slate) anchored by a subtle `1.5pt` vertical left bar (`#CBD5E1`).
  - Matching bilingual primitives throughout: `\makestudyheader` (English title + Chinese subtitle), `\bilead`, `\bisection`, `\bisubsection`, `\bipara`, `bilist`/`\biitem`, and `\bifigure`.
  - Monolingual `[en]` and `[zh]` modes remain supported whenever single-language output is requested.
- **Built for Active Digital Reading & Annotation**:
  - Zero heavy dark banners, zero drop shadows on prose, and zero noisy callout boxes—95%+ of the page stays pure white so the reader's own highlights, underlines, and drawn boxes in Zotero / PDF readers always stand out cleanly.
- **Warm-Stone Editorial Storytelling Diagrams & Charts**:
  - Signature warm-stone outer mat (`#E8E5DC`) framing a rounded cream-white stage (`#FAF9F5`) with warm oatmeal sub-panels (`#EAE7DF`), putty dot-grid canvases (`#D6D2C7`), and calm organic accents (Forest Emerald `#1B7F5C`, Terracotta Crimson `#B83B35`, Soft Sky Blue `#3B76B8`, Editorial Lavender `#6D4DC7`).
  - Documented blueprints in [`references/diagram-spec.md`](./references/diagram-spec.md) for **6 storytelling archetypes**: annotated pipelines with failure lollipops, two-tier context + time-series charts, state-space dot-grid matrices, parallel-track diffs, nested feedback loops with dim-and-focus progression, and small-multiples sparklines / terracotta bar charts.
- **Engineering-Narrative Playbook & Anti-Fluff Discipline**:
  - Enforces a 6-stage monograph arc (mental model hook → causal problem escalation → mechanism decomposition → unifying model → honest metrics & regressions → distilled run-in principles) and strictly bans hollow platitudes.
- **Automated Build & Visual QA (`scripts/build_pdf.py`)**:
  - Compiles via **Tectonic** (or automatic **XeLaTeX** fallback).
  - Converts sibling/figure `.svg` diagrams losslessly to vector `.pdf` via `rsvg-convert` (with `cairosvg` fallback).
  - Renders crisp color PNG previews (`pdftoppm`, with built-in macOS PDFKit fallback) and runs A4 / embedded-font preflight checks.

---

## Layout & Language Options

Pass options to `\usepackage[...]{print-study}`:

| Option | Purpose | Best For |
| :--- | :--- | :--- |
| `bilingual` *(default)* | English-primary serif prose + quiet left-bar Chinese companion underneath | Technical monographs, research reports, architecture deep dives |
| `en` / `zh` | Monolingual English or Chinese (`Figure/Table` vs. `图/表`) | Single-language memos or guides |
| `study` *(default)* | Balanced single-column measure (`164 mm` body, `23 mm` L/R margins) | Deep reading & comfortable Zotero annotation |
| `compact` | High-density single-column (`176 mm` body) | Dense technical specs and tables |
| `margin` | Wide-margin Tufte sidenote layout (`135 mm` body + `58 mm` notes) | Monographs with `\sidenote` commentary |
| `twocol` | 2-column reference layout | Compact multi-topic briefs |

---

## Installation

Works with **Claude Code**, **Codex CLI**, **Cursor**, **Antigravity**, and any agent supporting `SKILL.md`.

### Via `skills` CLI

```bash
npx skills add HelloAnner/print-study-pdf
```

### Via Git Clone & Symlink

```bash
git clone https://github.com/HelloAnner/print-study-pdf.git ~/skills/print-study-pdf

# Symlink to the agent skill directory you use:
ln -s ~/skills/print-study-pdf ~/.agents/skills/print-study-pdf
ln -s ~/skills/print-study-pdf ~/.claude/skills/print-study-pdf
ln -s ~/skills/print-study-pdf ~/.codex/skills/print-study-pdf
ln -s ~/skills/print-study-pdf ~/.gemini/skills/print-study-pdf
```

---

## Toolchain Requirements

| Tool | Required? | Purpose | macOS | Ubuntu / Debian | Windows |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `tectonic` or `xelatex` | **Required** | Unicode/OpenType LaTeX compiler | `brew install tectonic` | `cargo install tectonic` | `winget install tectonic-typesetting.tectonic` |
| `rsvg-convert` or `cairosvg` | Only for SVG diagrams | Lossless SVG → vector PDF | `brew install librsvg` | `sudo apt install librsvg2-bin` | `pip install cairosvg` |
| `poppler` (`pdftoppm`, `pdfinfo`, `pdffonts`) | Recommended | Color QA PNGs & font preflight (macOS also supports built-in PDFKit previews) | `brew install poppler` | `sudo apt install poppler-utils` | `winget install oschwartz10612.Poppler` |

```bash
python3 scripts/build_pdf.py --check-env
```

---

## Quick Start

```bash
# Flagship bilingual editorial monograph with 3 warm-stone SVG diagrams
python3 scripts/build_pdf.py examples/sample-study-note.tex \
  -o ./output/innodb-bilingual.pdf \
  --preview-dir /tmp/print-study-qa

# Monolingual English Tufte margin monograph
python3 scripts/build_pdf.py examples/sample-en-margin.tex \
  -o ./output/raft-consensus.pdf \
  --preview-dir /tmp/print-study-qa

# Monolingual Chinese engineering guide
python3 scripts/build_pdf.py examples/sample-plain-prose.tex \
  -o ./output/cache-consistency.pdf \
  --preview-dir /tmp/print-study-qa
```

---

## Repository Structure

```text
.
├── SKILL.md                                  # Bilingual editorial format, narrative playbook & QA workflow
├── scripts/
│   └── build_pdf.py                          # --check-env, SVG->PDF, Tectonic/XeLaTeX build & QA
├── templates/
│   ├── print-study.sty                       # KOMA-Script bilingual editorial style & font chains
│   ├── document-template.tex                 # Default bilingual starter skeleton ([study,bilingual])
│   └── document-template-zh.tex              # Optional monolingual Chinese skeleton ([study,zh])
├── references/
│   ├── typography-and-components.md          # Bilingual macros (\bipara, \bisection, \bifigure) & tables
│   └── diagram-spec.md                       # Warm-stone editorial SVG diagram & chart spec (6 archetypes)
├── examples/
│   ├── sample-study-note.tex                 # Flagship bilingual InnoDB monograph ([study,bilingual])
│   ├── sample-en-margin.tex                  # English Raft monograph ([margin,en])
│   ├── sample-plain-prose.tex                # Chinese engineering guide ([study,zh])
│   └── figures/
│       ├── fig1-mvcc-readview.svg            # Warm-stone annotated pipeline + failure lollipops
│       ├── fig2-btree-lock-model.svg         # Warm-stone state-space dot-grid matrix
│       └── fig3-latency-rollout.svg          # Two-tier context strip + annotated time-series chart
├── assets/                                   # Rendered showcase previews for README
├── LICENSE
└── README.md
```

## License

[MIT](./LICENSE)
