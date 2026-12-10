# `print-study-pdf` — Print-Ready Editorial Study PDF Agent Skill

An [Agent Skill](https://agentskills.io/) that generates **MIT-handout-grade, typography-led, B&W-laser-safe A4 PDFs** using **KOMA-Script (`scrartcl`) + Tectonic (XeTeX)**, with cross-platform English & Chinese font fallbacks, optional lossless vector SVG-to-PDF diagrams, and an automated **Print Preflight & Grayscale QA** pipeline.

> **Composable workflow:** Pair with [`HelloAnner/tech-narrative`](https://github.com/HelloAnner/tech-narrative) to first lock the causal technical narrative and quantitative substance, then hand it to `print-study-pdf` for publication-grade A4 typesetting.

---

## Showcase

<table>
  <tr>
    <th width="50%">English Monograph — Tufte Margin Mode (<code>[margin,en]</code>)</th>
    <th width="50%">Chinese Text-First — Zero-Box Typography (<code>[study,zh]</code>)</th>
  </tr>
  <tr>
    <td><img src="./assets/preview-en-margin.png" alt="English Raft consensus monograph in Tufte margin mode" /></td>
    <td><img src="./assets/preview-zh-prose.png" alt="Chinese text-first technical note without boxes or diagrams" /></td>
  </tr>
  <tr>
    <th>Bilingual Technical Note + Vector SVG (Color Screen View)</th>
    <th>600 DPI B&amp;W Laser Simulation (Lossless Grayscale Preflight)</th>
  </tr>
  <tr>
    <td><img src="./assets/preview-zh-diagram-color.png" alt="Chinese InnoDB MVCC diagram and three-line table in color" /></td>
    <td><img src="./assets/preview-zh-diagram-bw.png" alt="Grayscale print simulation verifying zero information loss in B&W" /></td>
  </tr>
</table>

---

## Key Capabilities

- **Substance-First, Zero-Fluff Editorial Discipline**: enforces concrete anchors (real identifiers, exact parameters/units, configs, trade-offs, failure boundaries) and bans hollow platitudes, decorative pill badges, metadata clutter, and reader-coaching filler.
- **Typography-Led Restraint**: inspired by MIT lecture notes, MIT Press monographs, and Butterick's *Practical Typography*. Clean serif/sans/mono contrast, `\keyterm` scan anchors, `\codeinline` tokens, `booktabs` three-line tables, display math, and strictly optional callout boxes & diagrams.
- **Four A4 Layout Modes + Bilingual Support**: combine freely in `\usepackage[...]{print-study}`:

| Option | Geometry & Leading | Best For |
| :--- | :--- | :--- |
| `study` *(default)* | Symmetric centered `166 mm` body (`22 mm` L/R, `20/19 mm` T/B) | Paper study & annotation with balanced proportions |
| `compact` | High-density `176 mm` body (`18 mm` L, `16 mm` R) | Reference handouts maximizing information per sheet |
| `margin` | Tufte asymmetric (`135 mm` body + `58 mm` right sidenote column) | Monographs with explicit printed `\sidenote` commentary |
| `twocol` | 2-column reference sheet (`14 mm` printer-safe margins) | Multi-topic quick-reference sheets |
| `twoside` | Duplex binding gutter + mirrored running headers/footers | Double-sided printing & binding |
| `en` / `zh` | Calibrated line spread, hyphenation, and `Figure/Table` vs. `图/表` labels | English-primary or Chinese/bilingual typesetting |

- **600 DPI B&W Laser Print Engineering**:
  - Restrained 3-hue palette (**Oxford Navy `#16325B`**, **Deep Teal `#165B63`**, **Deep Rust `#8F301B`**) calibrated at `L <= 34%` for crisp text and `90%–93%` luminance washes so nothing speckles or turns muddy in grayscale.
  - Zero large solid black blocks; diagrams pair color with redundant non-color encoding (stroke weight, dash patterns, `<pattern>` hatches, explicit `✓`/`✗` markers).
- **Automated Build & Print Preflight (`scripts/build_pdf.py`)**:
  - Compiles via **Tectonic** (single binary; no 4 GB TeX Live install required).
  - Automatically converts sibling/figure `.svg` diagrams to vector `.pdf` via `rsvg-convert` (with `cairosvg` fallback).
  - Renders both color (`page-*.png`) and B&W print simulation (`gray-*.png`) previews for visual QA.
  - Runs automated **Print Preflight**: exact A4 geometry (`595.28 x 841.89 pts`), 100% embedded fonts with `ToUnicode` mappings (`pdffonts`), and per-page pixel dark-ink & `heavy-dark-blocks=0` checks.
- **Cross-Platform Font Fallbacks**: layered `\IfFontExistsTF` chains in [`templates/print-study.sty`](./templates/print-study.sty) compile cleanly across macOS, Linux, and Windows (down to Tectonic built-in fonts if optional system fonts are absent).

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
| `tectonic` | **Required** | XeTeX-compatible LaTeX compiler | `brew install tectonic` | `cargo install tectonic` | `winget install tectonic-typesetting.tectonic` |
| `rsvg-convert` or `cairosvg` | Only for SVG diagrams | Lossless SVG → vector PDF | `brew install librsvg` | `sudo apt install librsvg2-bin` | `pip install cairosvg` |
| `poppler` (`pdftoppm`, `pdfinfo`, `pdffonts`) | Recommended | Color/B&W QA PNGs & font preflight | `brew install poppler` | `sudo apt install poppler-utils` | `winget install oschwartz10612.Poppler` |
| `Pillow` | Optional | Grayscale ink-density & heavy-block check | `pip install pillow` | `pip install pillow` | `pip install pillow` |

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

Compile any bundled example and inspect both color and B&W print simulation previews:

```bash
# English Tufte margin monograph
python3 scripts/build_pdf.py examples/sample-en-margin.tex \
  -o ./output/raft-consensus.pdf \
  --preview-dir /tmp/print-study-qa \
  --gray-preview

# Chinese text-first technical note (zero boxes, zero diagrams)
python3 scripts/build_pdf.py examples/sample-plain-prose.tex \
  -o ./output/cache-consistency.pdf

# Bilingual monograph with vector SVG diagrams
python3 scripts/build_pdf.py examples/sample-study-note.tex \
  -o ./output/innodb-mvcc.pdf \
  --preview-dir /tmp/print-study-qa \
  --gray-preview
```

---

## Repository Structure

```text
.
├── SKILL.md                                  # Editorial discipline, layout options & QA workflow
├── scripts/
│   └── build_pdf.py                          # --check-env, SVG->PDF, Tectonic compile & print preflight
├── templates/
│   ├── print-study.sty                       # KOMA-Script style package & cross-platform font chains
│   ├── document-template.tex                 # English starter skeleton ([study,en])
│   └── document-template-zh.tex              # Chinese starter skeleton ([study,zh])
├── references/
│   ├── typography-and-components.md          # Macros, tables, listings & semantic boxes reference
│   └── diagram-spec.md                       # 600 DPI print-calibrated SVG diagram specification
├── examples/
│   ├── sample-en-margin.tex                  # English Raft monograph ([margin,en])
│   ├── sample-plain-prose.tex                # Chinese text-first example ([study,zh])
│   ├── sample-study-note.tex                 # Bilingual InnoDB deep dive with vector SVGs
│   └── figures/
│       ├── fig1-mvcc-readview.svg
│       └── fig2-btree-lock-model.svg
├── assets/                                   # Rendered showcase previews for README
├── LICENSE
└── README.md
```

## License

[MIT](./LICENSE)
