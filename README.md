# `print-study-pdf` — Editorial A4 Digital PDF Agent Skill

An [Agent Skill](https://agentskills.io/) that generates **clean, publication-grade, annotation-friendly A4 digital PDFs** modeled on **Anthropic Engineering's monograph aesthetic**—using **KOMA-Script (`scrartcl`) + Tectonic / XeLaTeX** and **warm-stone vector SVG diagrams & charts**.

- **Default language**: natural, direct **Chinese prose + Chinese Warm-Stone SVG diagrams** (keeping standard English technical terms intact; zero AI-flavor clichés, zero translationese).
- **Explicit English opt-in (`use english`)**: pass `[en]` to switch **both prose and SVG diagrams** to **plain, simple, precise English**.

> **Composable suite:** Pair with [`HelloAnner/tech-narrative`](https://github.com/HelloAnner/tech-narrative) (causal technical narrative) and [`HelloAnner/diagram`](https://github.com/HelloAnner/diagram) (shared Warm-Stone SVG & Retina PNG diagrams/charts), then hand off to `print-study-pdf` for crisp A4 typesetting.

---

## Showcase (Default Chinese Prose + Plain-English Warm-Stone Diagrams)

<table>
  <tr>
    <th width="50%">Masthead, Lead &amp; English Warm-Stone Pipeline (Page 1)</th>
    <th width="50%">Prose, Mechanisms &amp; English Dot-Grid Matrix (Page 2)</th>
  </tr>
  <tr>
    <td><img src="./assets/preview-zh-p1.png" alt="Chinese masthead, lead block, Songti serif prose and English warm-stone pipeline diagram" /></td>
    <td><img src="./assets/preview-zh-dotgrid.png" alt="Chinese engineering monograph with English warm-stone state-space dot-grid matrix" /></td>
  </tr>
  <tr>
    <th>Light-Header Zebra Table &amp; Time-Series Chart (Page 3)</th>
    <th>Bold Run-In Engineering Judgments (Page 4)</th>
  </tr>
  <tr>
    <td><img src="./assets/preview-zh-timeseries.png" alt="Clean Chinese zebra table with English warm-stone two-tier time-series chart" /></td>
    <td><img src="./assets/preview-zh-lessons.png" alt="Clean gallery-white Chinese bold run-in lessons built for Zotero highlighting" /></td>
  </tr>
</table>

---

## Key Capabilities

- **Default Natural Chinese PDF + Language-Matched Diagrams (`[en]` Opt-In)**:
  - Defaults to crisp **Chinese Song/Noto Serif prose** paired with clean Sans headings, light-header zebra tables (`studytable`), borderless inline code chips (`\codeinline`), and **language-matched Warm-Stone SVG figures** (Chinese labels + standard English tech terms in Chinese PDFs; plain English in `[en]` PDFs).
  - Enforces strict **anti-AI-flavor & anti-translationese** discipline for Chinese prose (short active sentences, concrete subjects, zero consulting fluff or English-syntax calques).
  - Switches both prose and SVG diagrams to **plain, direct, easy-to-read English** (exact technical terms + everyday verbs) only when explicitly requested (`use english` → `\usepackage[en,study]{print-study}`).
- **Built for Active Digital Reading & Annotation**:
  - Warm Ivory digital canvas (`#FAF9F5`, modeled on Anthropic Research's `working-with-ai`, with `[white]`/`[print]` opt-in), warm charcoal ink (`#141413`), generous reading margins (`28mm` L/R), zero heavy dark banners, zero cold-blue chrome, and zero noisy callout boxes—so the reader's own highlights, underlines, and drawn boxes in Zotero / PDF readers stand out effortlessly.
- **Warm-Stone Storytelling Diagrams & Charts (True Visualization, Unified with `diagram`)**:
  - **Visual perspective, never text-in-boxes**: every diagram encodes insight through geometry, proportion, coordinates, topology, boundaries, alignment, or density—producing a concept from a distinct visual angle rather than repackaging prose into rectangular cards.
  - Rounded Warm Stone outer gallery mat (`#E8E6DC`, `rx="14"`, headerless by default in PDFs—zero `FIG XX` eyebrows or subtitle bloat) framing a bright-warm inner stage (`#FAFAF8`, `rx="12"`), borderless soft tint bands (`#F7EDE8`, `#E7EEF6`, `#EDF3EE`), and at most 2 restrained organic accents per figure (Anthropic Clay `#D97757`, Cobalt Blue `#3987E5`, Muted Fig `#C46686`, Warm Sage-Olive `#5E8A6A`).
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
| `zh` *(default)* | Chinese prose (`xeCJK`, `图`/`表` labels) + Chinese SVG figures | Default mode unless user explicitly requests English |
| `en` | Pure English prose (`Figure`/`Table` labels) + English SVG figures | Activated only on explicit `use english` |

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
├── SKILL.md                                  # Chinese-default + [en] opt-in format, narrative playbook & QA workflow
├── scripts/
│   └── build_pdf.py                          # --check-env, SVG->PDF, Tectonic/XeLaTeX build & QA
├── templates/
│   ├── print-study.sty                       # KOMA-Script editorial style (CJK + Latin font chains, zh default + en)
│   ├── document-template.tex                 # Default Chinese starter skeleton ([study])
│   └── document-template-en.tex              # Explicit English starter skeleton ([en,study])
├── references/
│   ├── typography-and-components.md          # Masthead, sections, figures, tables & code blocks
│   └── diagram-spec.md                       # Warm-stone English SVG diagram & chart spec (6 archetypes)
├── examples/
│   ├── sample-study-note.tex                 # Flagship default Chinese InnoDB monograph ([study]) + 3 English SVGs
│   ├── sample-en-margin.tex                  # Explicit English Raft monograph ([en,margin])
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
