# Warm-Stone Editorial Vector Diagram & Chart Specification (Anthropic `working-with-ai` Aligned)

Diagrams and charts in `print-study-pdf` are authored as **standalone vector SVG** and compiled to **lossless vector PDF** via `rsvg-convert -f pdf`. Every figure follows the **Anthropic Warm-Stone Gallery** visual language (benchmarked directly to `https://www.anthropic.com/research/working-with-ai`): **a clean rounded warm-stone gallery mat (`#E8E6DC`) framing a bright-warm inner stage (`#FAFAF8`)—with zero redundant `FIG XX` eyebrows or subtitle sentences duplicating the LaTeX caption below**, borderless soft tint bands, at most 2 organic accents per figure, generous padding, and zero visual clutter.

---

## 1. Core Storytelling & Craft Principles

0. **True Visualization Over Text-in-Boxes (核心铁律：图是可视化的体现，不是文字的堆砌)**
   - **Produce a concept from a distinct visual-spatial angle—never repackage prose into boxes.** Prose explains linearly; a diagram earns its place ONLY by encoding insight through **visual geometry**:
     - *Position / 2D Space* (scatter, quadrant, trade-off frontier: e.g., organizational change vs. business value)
     - *Magnitude / Proportion* (bar length, bubble area, width/split ratio: e.g., `80%` bypass vs. `20%` compute, `17×` cost compression)
     - *Topology / Boundary / Containment* (traffic forks, bypass lanes, hard kernel walls, failure lollipops pinned to exact hops)
     - *Alignment / Density / Nesting* (aligned parallel tracks exposing exact divergence, dot-grid islands vs. untested space, concentric timescale loops)
   - **Pass the Squint / Blur Test**: Blur the figure's text. If you can no longer perceive the core thesis—only seeing 3–4 identical boxes full of text lines—it is **text stacking, NOT visualization**. Strip the text wall and redesign around visual structure; keep text strictly as short anchors + exact numbers.
1. **Every figure tells one clear story**: Never draw a generic architecture dump or a boxed summary of the preceding section. Each diagram isolates a single tension, mechanism, proportion, failure mode, or empirical trajectory that prose alone cannot convey in 3 seconds.
2. **Three-tier warm depth & Zero Redundant Top Header (严禁图顶堆砌冗余文字头)**:
   - **Page canvas**: `#FAF9F5` (Anthropic Ivory Light)
   - **Outer figure mat**: **`#E8E6DC` with rounded corners (`rx="14"`)**. Because LaTeX `\studyfigure` already prints `图 X` and the full caption underneath, **NEVER stack a 2- or 3-line header inside the SVG mat** (strictly ban `FIG 04 · ENGLISH KICKER` eyebrows, long colon-stuffed titles, and explanatory subtitle sentences).
     - **PDF default (Headerless Symmetric Mat)**: `16px` uniform `#E8E6DC` padding on all 4 sides (`stage` starts directly at `y="16"`), leaving 100% of title/explanation to the LaTeX caption below.
     - **Standalone data-chart exception (Single-Line Headline Only)**: At most **ONE** ultra-short centered takeaway line (`<= 14` Chinese chars / `4–8` English words, `15px` Bold `#141413` at `y="33"`, `stage` at `y="48"`)—zero eyebrow above it, zero subtitle below it.
   - **Inner stage**: **`#FAFAF8` (`rx="12"`)** — bright warm white that feels luminous and crisp inside the mat.
3. **Strict ≤ 2 organic accents per figure**: Never stack 4–5 bright colors (green + purple + blue + crimson) on one canvas. Pick **1 primary accent + 1 contrast accent + warm neutral grays** (e.g., Anthropic Clay `#D97757` + Cobalt Blue `#3987E5`, or Sage-Olive `#5E8A6A` + Clay `#D97757`). Ban high-saturation purple pills and harsh dark/blood-red solid top banners.
4. **Borderless soft tint bands over nested boxes**: Group regions with borderless ultra-soft washes (`#F7EDE8` clay wash, `#E7EEF6` blue wash, `#EDF3EE` sage wash, `#F2F0E8` oatmeal) and whisper hairlines (`#D8D5CB`, `0.8–1.0px`) instead of three layers of thick colored borders. Reserve `1.4px` colored borders strictly for the single primary focal node or final architecture.
5. **Concrete signal & readable scale (`>= 10.2px`)**: Populate nodes and annotations with real component names, latencies, failure modes, and counts—never buzzwords. Keep minimum body text inside SVG at **`>= 10.2px`** on an `820px` canvas (maximum 1 bold title + 2 crisp short lines per card) with generous padding.
6. **Match the PDF language inside figures**: Concise, natural **Chinese** + standard English technical terms (`ReadView`, `WAL`, `P99`, `16 KB`) in default Chinese PDFs; short, simple, precise **plain English** in `[en]` PDFs (`use english`).

---

## 2. Exact Anthropic-Aligned Warm-Stone Color System

| Semantic Role | Primary Stroke / Text / Solid | Soft Tint Band / Area Wash | Usage |
| :--- | :--- | :--- | :--- |
| **Gallery Outer Mat** | *(none — rounded `rx="14"`)* | `#E8E6DC` | Outer rounded canvas mat (PDF default: symmetric `16px` inset, headerless; standalone chart: optional single short line `48px` top band, ZERO eyebrow/subtitle) |
| **Inner Stage Card** | *(none — flat edge against mat)* | `#FAFAF8` | Main rounded inner stage (`rx="12"`) hosting the diagram or chart |
| **Neutral Sub-Zone / Card** | `#D8D5CB` (`0.9–1.0px` hairline) | `#F2F0E8` / `#FFFFFF` | Neutral grouped zones, step cards, baseline pills |
| **Matrix / Baseline Backdrop** | `#C8C4B8` (`1px` optional) | `#E2DFD5` | Dot-grid state spaces, legacy/baseline comparison bars |
| **Warm Ink Ramp** | `#141413` (title) / `#3A3935` (body) / `#73726C` (muted) | — | Headings, node text, axes, arrows (`#73726C`), whisper hairlines (`#E5E2D9`) |
| **Anthropic Clay (Primary Highlight)** | `#D97757` (`#B85233` dark text) | `#F7EDE8` | Core takeaway, primary focus, key evolution arrows, highlight scatter/bars |
| **Cobalt Blue (Contrast / Flow)** | `#3987E5` (`#2463AE` dark text) | `#E7EEF6` | Active pipeline steps, secondary comparison track, business/non-tech series |
| **Muted Fig (Risk / Cut / Failure)** | `#C46686` (`#9F3F5E` dark text) or `#C45746` | `#F8ECEF` / `#FAF0EE` | Observed failure lollipops, cost cuts, regressions (replaces harsh `#B83333`) |
| **Warm Sage-Olive (Verified / Final)** | `#5E8A6A` / `#788C5D` (`#3B6147` dark text) | `#EDF3EE` | Verified paths, final target state, safe islands, median parity curves |

---

## 3. Six Signature Visual Storytelling Archetypes

Choose the archetype that best fits each section (aim for 1–2 distinct archetypes per 2–3 pages):

### Archetype A — Annotated Pipeline + Failure Lollipops
- **Structure**: Rounded `#E8E6DC` mat (`rx="14"`) with top title → `#FAFAF8` stage (`rx="12"`). Two borderless soft-oatmeal (`#F2F0E8`) or soft-blue (`#E7EEF6`) grouped zones flanking a neutral anchor node. Clean white/soft-blue step cards (`#FFFFFF` or `#E7EEF6`, `1px` `#C9D8EB` stroke) with subtle open-chevron arrows (`#73726C`).
- **Failure Lollipops**: vertical muted-clay/fig stems (`1.3px`, `#C45746`) dropping to a **solid dot (`r="5.5"`, `#C45746`)** for observed bugs or a **hollow ring (`fill="#FAFAF8"`, `1.8px` `#C45746`)** for prevented risks, with crisp 2–3 line captions (`>= 10.2px`). Avoid loud dark solid pill headers perched on top; use clean soft-tinted inline badges (`#F7EDE8` fill, `#B85233` bold text) instead.

### Archetype B — Two-Tier Context Strip + Annotated Time-Series Chart
- **Structure**: Top `#FAFAF8` mini-stage highlighting the measured pipeline segment in soft sage (`#EDF3EE` fill, `#5E8A6A` `1.4px` stroke) + bottom `#FAFAF8` chart stage with clean L-axes (`#73726C`, `1px`), whisper horizontal gridlines (`#E5E2D9`), pale sage/clay area wash beneath a `2.4px` curve, large bold anchor numbers (`16–18px` `#141413`), and clean phase strips below the x-axis.

### Archetype C — Coverage / State-Space Dot-Grid Matrix
- **Structure**: Soft putty matrix (`#E2DFD5`, `rx="10"`) filled with faint warm dots (`#B8B4A8`, `r="1.8"`). Crisp `#FAFAF8` rounded islands (`#5E8A6A` `1.4px` stroke) enclosing verified dots, contrasted against scattered hollow clay/fig rings (`#D97757` / `#C45746`) showing missed combinatorial edge cases.

### Archetype D — Aligned Parallel Tracks / Horizontal Role-or-Stack Comparison
- **Structure**: Vertically stacked aligned tracks or clean side-by-side borderless soft tint bands (`#F2F0E8` legacy vs. `#EDF3EE` or `#F7EDE8` target), or ultra-clean text-to-text arrow lists (like `working-with-ai`'s "Broadening roles" diagram using `#D97757` clay arrows with zero unnecessary boxes!).

### Archetype E — Nested Multi-Timescale Feedback Loops + Dim-and-Focus Zoom
- **Structure**: Three concentric rounded `#FAFAF8` / `#F2F0E8` frames (`1px` `#C8C4B8` stroke, `rx="12"`) anchored to a bottom timescale arrow. When zooming into one loop, reuse the identical frame silhouette and dim inactive loops (`opacity="0.28"`).

### Archetype F — Small-Multiples Metric Sparklines & Anthropic Horizontal / Vertical Bar Charts
- **Structure**: Side-by-side `#FAFAF8` cards inside one rounded `#E8E6DC` mat (`rx="14"`), or clean grouped horizontal bars (like `working-with-ai`'s Figure 2: Cobalt Blue `#3987E5`, Fig `#C46686`, Clay `#D97757`, Warm Gray `#73726C`, `rx="3"` bar tips, bold direct percentage/cost labels right next to each bar, zero legend box).

---

## 4. Technical SVG Craft Rules

- **Standard canvas width**: **`viewBox="0 0 820 H"`** (explicit `width="820" height="H"`).
  - Outer mat: `<rect x="0" y="0" width="820" height="H" rx="14" fill="#E8E6DC"/>`
  - **PDF default (Headerless Mat — zero caption duplication)**: `<rect x="16" y="16" width="788" height="H-32" rx="12" fill="#FAFAF8"/>`.
  - **Optional single-line headline (data charts only)**: ONE short centered line at `y="33"` (`15.0px` Bold `#141413`, `<= 14` CJK chars / `4–8` English words), then `<rect x="16" y="48" width="788" height="H-64" rx="12" fill="#FAFAF8"/>`. **Strictly forbidden**: `FIG XX · ...` eyebrows and explanatory subtitle lines under the title!
- **Typography scale (on `820px` canvas)**:
  - Mat Top Title: **`15.0px–16.0px` Bold** (`#141413`)
  - Zone / Panel Heading: **`12.0px–12.8px` Bold** (`#141413`)
  - Node Title / Bold Callout: **`11.0px–11.5px` Bold** (`#141413`)
  - Body / Subtitle / Axis / Lollipop Caption: **`10.2px–10.8px`** (`#3A3935` or `#73726C`) — never drop below `10.0px` for readable prose!
  - Big Chart Anchor Numbers: **`15.5px–18.0px` Bold** (`#141413`)
- **Cross-platform font stack**:
  - Sans: `font-family="Helvetica Neue, Inter, PingFang SC, Hiragino Sans GB, Noto Sans CJK SC, STHeiti, sans-serif"`
  - Mono: `font-family="Maple Mono NF CN, JetBrains Mono, DejaVu Sans Mono, monospace"`
- **Generous internal padding**: Keep `>= 14–16px` horizontal padding inside cards and `>= 16–20px` gutters between zones. Never pack 4–5 tiny lines inside a narrow box.
- **Verify visually**: Always compile via `scripts/build_pdf.py --preview-dir ...` and inspect every rendered page PNG with `read_file`.
