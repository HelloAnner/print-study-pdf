# `print-study-pdf` — English Editorial A4 Digital PDF Agent Skill

An [Agent Skill](https://agentskills.io/) that generates **clean, publication-grade, annotation-friendly, strictly English-only A4 digital PDFs** modeled on **Anthropic Engineering's monograph aesthetic**—using **KOMA-Script (`scrartcl`) + Tectonic / XeLaTeX** and **warm-stone storytelling vector SVG diagrams & charts**.

> **Composable suite:** Pair with [`HelloAnner/tech-narrative`](https://github.com/HelloAnner/tech-narrative) (causal technical narrative) and [`HelloAnner/diagram`](https://github.com/HelloAnner/diagram) (shared Warm-Stone SVG & Retina PNG diagrams/charts), then hand off to `print-study-pdf` for crisp English A4 typesetting.

---

## Showcase

<table>
  <tr>
    <th width="50%">Masthead, Lead &amp; Warm-Stone Pipeline (Page 1)</th>
    <th width="50%">Prose, Run-In Theses &amp; Dot-Grid Matrix (Page 2)</th>
  </tr>
  <tr>
    <td><img src="./assets/preview-en-p1.png" alt="English masthead, lead block, serif prose and warm-stone pipeline diagram" /></td>
    <td><img src="./assets/preview-en-dotgrid.png" alt="English engineering monograph with warm-stone state-space dot-grid matrix" /></td>
  </tr>
  <tr>
    <th>Editorial Lists &amp; Light-Header Zebra Table (Page 3)</th>
    <th>Two-Tier Context + Time-Series Chart &amp; Lessons (Page 4)</th>
  </tr>
  <tr>
    <td><img src="./assets/preview-en-table.png" alt="Clean English editorial bullet list and light-header zebra table" /></td>
    <td><img src="./assets/preview-en-timeseries.png" alt="Warm-stone two-tier context strip, emerald time-series chart and bold run-in lessons" /></td>
  </tr>
</table>

---

## Key Capabilities

- **Strictly English-Only, Plain & Precise Prose**:
  - Crisp **English Charter / Source Serif 4 prose** paired with clean Sans headings, light-header zebra tables (`studytable`), borderless inline code chips (`\codeinline`), and English SVG/figure captions.
  - Defaults to **plain, direct, easy-to-read English with exact technical terms** (short active sentences, common everyday verbs—never over-complicated or ornate vocabulary). Even when source notes or prompts are in another language, all PDF output is synthesized cleanly into accessible engineering English with zero bilingual clutter.
- **Built for Active Digital Reading & Annotation**:
  - Pure gallery-white canvas with zero heavy dark banners, zero drop shadows on prose, and zero noisy callout boxes—so the reader's own highlights, underlines, and drawn boxes in Zotero / PDF readers always stand out cleanly.
- **Warm-Stone Storytelling Diagrams & Charts (Unified with `diagram`)**:
  - Warm stone outer mat (`#E8E5DC`) framing a rounded cream-white stage (`#FAF9F5`) with warm oatmeal sub-panels (`#EAE7DF`), putty dot-grid backdrops (`#D6D2C7`), and calm organic accents (Forest Emerald `#1B7F5C`, Terracotta Crimson `#B83B35`, Soft Sky Blue `#3B76B8`, Editorial Lavender `#6D4DC7`).
  - Covers all **6 storytelling archetypes** in [`references/diagram-spec.md`](./references/diagram-spec.md) and [`HelloAnner/diagram`](https://github.com/HelloAnner/diagram).
- **Engineering-Narrative Playbook & Anti-Fluff Discipline**:
  - Enforces a 6-stage monograph arc (mental model hook → causal problem escalation → mechanism decomposition → unifying model → honest metrics & regressions → distilled run-in principles) and strictly bans vague platitudes.
- **Automated Build & Visual QA (`scripts/build_pdf.py`)**:
  - Compiles via **Tectonic** (or automatic **XeLaTeX** fallback).
  - Converts `.svg` figures losslessly to vector `.pdf` via `rsvg-convert` (with `cairosvg` fallback).
  - Renders color PNG previews (`pdftoppm`, with built-in macOS PDFKit fallback) and runs A4 / embedded-font preflight checks.

---

## Layout Options

Pass options to `\usepackage[...]{print-study}`:

| Option | Geometry & Leading | Best For |
| :--- | :--- | :--- |
| `study` *(default)* | Balanced single-column (`164 mm` body, `23 mm` L/R, `1.34` leading) | Technical monographs, research essays, architecture specs & Zotero annotation |
| `compact` | Higher-density single-column (`176 mm` body, `1.26` leading) | Dense technical specs and multi-table comparisons |
| `margin` | Wide-margin Tufte sidenote layout (`135 mm` body + `58 mm` right notes) | Essays with explicit `\sidenote` commentary |
| `twocol` | 2-column executive layout (`15 mm` margins, `7 mm` gutter) | Compact multi-topic reference briefs |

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

# Symlink to the agent skill directories you use:
ln -sfn ~/skills/print-study-pdf ~/.agents/skills/print-study-pdf
ln -sfn ~/skills/print-study-pdf ~/.claude/skills/print-study-pdf
ln -sfn ~/skills/print-study-pdf ~/.codex/skills/print-study-pdf
ln -sfn ~/skills/print-study-pdf ~/.gemini/skills/print-study-pdf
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
# Flagship English editorial monograph with 3 warm-stone SVG diagrams
python3 scripts/build_pdf.py examples/sample-study-note.tex \
  -o ./output/innodb-monograph.pdf \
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
├── SKILL.md                                  # English-only editorial format, narrative playbook & QA workflow
├── scripts/
│   └── build_pdf.py                          # --check-env, SVG->PDF, Tectonic/XeLaTeX build & QA
├── templates/
│   ├── print-study.sty                       # KOMA-Script English editorial style & font chains
│   └── document-template.tex                 # Default English starter skeleton ([study])
├── references/
│   ├── typography-and-components.md          # Masthead, sections, figures, tables & code blocks
│   └── diagram-spec.md                       # Warm-stone editorial SVG diagram & chart spec (6 archetypes)
├── examples/
│   ├── sample-study-note.tex                 # Flagship English InnoDB monograph ([study])
│   ├── sample-en-margin.tex                  # English Raft monograph ([margin])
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
