# `print-study-pdf` — Modern Digital Editorial A4 PDF Agent Skill

An [Agent Skill](https://agentskills.io/) that generates **clean, publication-grade, annotation-friendly digital A4 PDFs** using **KOMA-Script (`scrartcl`) + Tectonic / XeLaTeX**, pairing rich structural typography and cross-platform English/Chinese font fallbacks with **modern vector SVG diagrams & data charts**.

> **Composable workflow:** Pair with [`HelloAnner/tech-narrative`](https://github.com/HelloAnner/tech-narrative) to first lock the causal technical narrative and quantitative substance, then hand it to `print-study-pdf` for crisp digital A4 typesetting.

---

## Showcase

<table>
  <tr>
    <th width="50%">Bilingual Monograph — Masthead, KPI Strip &amp; Formula (<code>[study,zh]</code>)</th>
    <th width="50%">Modern Vector SVG Diagram, Compare Columns &amp; Zebra Table</th>
  </tr>
  <tr>
    <td><img src="./assets/preview-zh-masthead.png" alt="Chinese InnoDB monograph masthead, KPI strip, summary and formula block" /></td>
    <td><img src="./assets/preview-zh-diagram-color.png" alt="Modern clean MVCC SVG diagram, side-by-side compare columns and zebra table" /></td>
  </tr>
  <tr>
    <th>Concise Engineering Guide — Lead, Compare Columns &amp; Open Stepper</th>
    <th>English Monograph — Tufte Sidenote Mode (<code>[margin,en]</code>)</th>
  </tr>
  <tr>
    <td><img src="./assets/preview-zh-prose.png" alt="Chinese caching engineering guide with clean editorial masthead and comparison cards" /></td>
    <td><img src="./assets/preview-en-margin.png" alt="English Raft consensus monograph in Tufte margin mode" /></td>
  </tr>
</table>

---

## Key Capabilities

- **Substance-First, Zero-Fluff Editorial Discipline**: enforces concrete anchors (real identifiers, exact parameters/units, configs, trade-offs, failure boundaries) and bans hollow platitudes and reader-coaching filler.
- **Clean, Annotation-Friendly Digital Aesthetic**: crafted purely for high-DPI screen reading and active annotation (Zotero, Preview, iPad). Gallery-white canvas, calm low-noise editorial palette, zero heavy dark blocks or drop-shadow clutter—so the reader's own highlights, underlines, and drawn boxes always stand out cleanly.
- **Rich Structural Component Toolkit**:
  - **Editorial Masthead** (`\makestudyheader` with optional category eyebrow, subtitle, metadata, and crisp two-tone accent rule)
  - **Economist-Style KPI Metric Strips** (`metricgrid` + `\metriccard`)
  - **Side-by-Side Comparison Columns** (`comparegrid` + `\comparecard`)
  - **Quiet Left-Bar Semantic Callouts** (`summarybox`, `conceptbox`, `insightbox`, `pitfallbox`, `formulabox`, `leadbox`, `pullquote`)
  - **Open Numbered Steppers** (`steplist` + `\stepitem`)
  - **Light-Header Zebra Tables** (`studytable` + `\thcell`) & **Light-Header Syntax-Highlighted Code Blocks** (`codeblock`)
- **Modern Vector Diagrams & Data Charts**: standalone SVG compiled losslessly to vector PDF via `rsvg-convert` (or `cairosvg` fallback), featuring crisp rounded panels, soft light header strips, harmonious pastel semantics, smooth Bezier/rounded-elbow routing, and direct data labels.
- **Four A4 Layout Modes + Bilingual Support**: combine freely in `\usepackage[...]{print-study}`:

| Option | Geometry & Leading | Best For |
| :--- | :--- | :--- |
| `study` *(default)* | Symmetric `168 mm` body (`21 mm` L/R, `19 mm` T/B) | Technical monographs, research reports, architecture specs |
| `compact` | High-density `178 mm` body (`16 mm` L/R, `17 mm` T/B) | Dense reference briefs and multi-table comparisons |
| `margin` | Tufte asymmetric (`135 mm` body + `58 mm` right sidenote column) | Monographs with `\sidenote` commentary alongside prose |
| `twocol` | 2-column executive layout (`15 mm` margins, `7 mm` gutter) | Compact multi-topic reference briefs |
| `en` / `zh` | Calibrated line spread, hyphenation, and `Figure/Table` vs. `图/表` labels | English-primary or Chinese/bilingual typesetting |

- **Automated Build & Visual QA (`scripts/build_pdf.py`)**:
  - Compiles via **Tectonic** (or automatic **XeLaTeX** fallback if TeX Live is installed).
  - Automatically converts `.svg` figures to lossless vector `.pdf` via `rsvg-convert` (with `cairosvg` fallback).
  - Renders crisp color PNG previews (`pdftoppm`, with automatic macOS PDFKit fallback) for visual QA.
  - Runs automated **PDF Preflight** verifying exact A4 dimensions and 100% embedded fonts with `ToUnicode` mappings.
- **Cross-Platform Font Fallbacks**: layered `\IfFontExistsTF` chains in [`templates/print-study.sty`](./templates/print-study.sty) compile cleanly across macOS, Linux, and Windows.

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

### Environment & Font Check

```bash
python3 scripts/build_pdf.py --check-env
```

For the sharpest bilingual output on Linux, installing Noto & JetBrains Mono fonts is recommended:

```bash
sudo apt install fonts-noto-core fonts-noto-cjk fonts-jetbrains-mono
```

---

## Quick Start

Compile any bundled example and inspect the rendered color previews:

```bash
# Bilingual technical monograph with KPI cards, modern SVG diagrams, zebra table & stepper
python3 scripts/build_pdf.py examples/sample-study-note.tex \
  -o ./output/innodb-mvcc.pdf \
  --preview-dir /tmp/print-study-qa

# Concise Chinese engineering guide with comparison columns & open stepper
python3 scripts/build_pdf.py examples/sample-plain-prose.tex \
  -o ./output/cache-consistency.pdf \
  --preview-dir /tmp/print-study-qa

# English Tufte margin monograph
python3 scripts/build_pdf.py examples/sample-en-margin.tex \
  -o ./output/raft-consensus.pdf \
  --preview-dir /tmp/print-study-qa
```

---

## Repository Structure

```text
.
├── SKILL.md                                  # Editorial discipline, layout toolkit & QA workflow
├── scripts/
│   └── build_pdf.py                          # --check-env, SVG->PDF, Tectonic/XeLaTeX build & QA
├── templates/
│   ├── print-study.sty                       # KOMA-Script digital editorial style & font chains
│   ├── document-template.tex                 # English starter skeleton ([study,en])
│   └── document-template-zh.tex              # Chinese starter skeleton ([study,zh])
├── references/
│   ├── typography-and-components.md          # Macros, KPI grids, compare cards, tables & steppers
│   └── diagram-spec.md                       # Clean modern vector SVG diagram & chart spec
├── examples/
│   ├── sample-study-note.tex                 # Bilingual InnoDB monograph with modern vector SVGs
│   ├── sample-plain-prose.tex                # Chinese engineering guide ([study,zh])
│   ├── sample-en-margin.tex                  # English Raft monograph ([margin,en])
│   └── figures/
│       ├── fig1-mvcc-readview.svg
│       └── fig2-btree-lock-model.svg
├── assets/                                   # Rendered showcase previews for README
├── LICENSE
└── README.md
```

## License

[MIT](./LICENSE)
