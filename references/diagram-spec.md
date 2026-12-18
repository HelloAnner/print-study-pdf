# Warm-Stone Editorial Vector Diagram & Chart Specification

Diagrams and charts in `print-study-pdf` are authored as **standalone vector SVG** and compiled to **lossless vector PDF** via `rsvg-convert -f pdf`. Every figure follows the **Warm-Stone Editorial Storytelling** visual language (benchmarked to modern research-engineering monographs such as Anthropic Engineering articles): **a calm warm-stone gallery mat framing a spacious cream-white stage**, muted organic accents, generous rounded geometry, direct plain-English annotations, and zero visual clutter.

---

## 1. Core Storytelling Principles

1. **Every figure tells one clear story**: Never draw a generic architecture dump. Each diagram isolates a single tension, mechanism, failure mode, or empirical trajectory that prose alone cannot convey in 3 seconds.
2. **Concrete signal over abstract labels**: Populate nodes and annotations with real component names, concrete failures, byte offsets, latencies, or counts (e.g., `A 1M limit read as 200K`, `20 options make over a million combinations`, `24% → 99.6%`)—never hollow buzzwords (`Core Engine`, `Smart Hub`, `Data Loop`).
3. **Plain, everyday English inside `print-study-pdf` figures** (matching the English-only PDF body): Use short, simple, precise English labels inside SVGs (common words + exact technical terms, bold 2–4 word titles + muted 1-line subtitles—never fancy or wordy phrasing), and provide the complete plain-English narrative caption directly beneath via `\studyfigure`.
   *(For standalone SVG/PNG diagrams in either Chinese or English contexts—where label language follows the surrounding article/note—plus full color tokens and copy-ready examples, see the companion `diagram` skill.)*
4. **Quiet enough for active annotation**: Zero drop shadows, zero dark solid banners, zero neon gradients, and zero heavy outer outlines. The warm stone mat cleanly frames the graphic on a white page while keeping the visual tone calm and dignified.

---

## 2. Exact Warm-Stone Editorial Color System

| Semantic Role | Primary Stroke / Text / Solid | Soft Fill / Area Wash | Usage |
| :--- | :--- | :--- | :--- |
| **Gallery Outer Mat** | — | `#E8E5DC` | Outer square/slightly-rounded canvas mat (`14–18px` padding around stage) |
| **Inner Stage Card** | *(none — flat edge against mat)* | `#FAF9F5` (or `#FFFFFF`) | Main rounded card (`rx="14"`–`16"`) hosting the diagram or chart |
| **Grouped Sub-Zone** | *(none or `#D8D4C9`)* | `#EAE7DF` | Pipeline stage groups (`Input path`, `Output path`), neutral comparison blocks |
| **Matrix / Data Backdrop** | `#B8B3A6` (1px optional) | `#D6D2C7` | Dot-grid state spaces, legacy/baseline comparison backdrops, phase bars |
| **Warm Ink & Secondary Text** | `#1F1E1C` (bold) / `#6E6B64` (muted) | — | Titles, axis labels, subtitles, arrows (`#7A766E`), hairlines (`#CCC7BA`) |
| **Forest Emerald (Verified / Metric)** | `#1B7F5C` | `#E4F2EC` (area wash) / `#FFFFFF` (island) | Verified paths, matching dots, median trend curves, checked state-space islands |
| **Terracotta Crimson (Bug / Surge)** | `#B83B35` / `#C85A3E` (bars) | `#B83333` (top pill banner, white text) | Failure lollipops (solid = found bug; hollow = prevented/missed), diffs, bar charts |
| **Soft Sky Blue (Active System)** | `#3B76B8` | `#EAF2FB` (node fill) / `#7BAAD8` (area) | New/target system steps, active pipeline modules, post-migration series |
| **Editorial Lavender (Agent / Auto)** | `#6D4DC7` | `#F2EEFD` | Autonomous agents, orchestration wrappers, automated verifiers |

---

## 3. Six Signature Visual Storytelling Archetypes

Choose the archetype that best fits the idea of each section (aim for 1–2 distinct archetypes per 2–3 pages so the document feels alive, varied, and deeply explanatory):

### Archetype A — Annotated Pipeline + Failure Lollipops
- **Best for**: Request lifecycles, data paths, distributed protocols, and concrete failure modes along each stage.
- **Structure**:
  - Warm stone mat (`#E8E5DC`) → Cream-white rounded stage (`#FAF9F5`, `rx="14"`).
  - Two or more warm oatmeal grouped zones (`#EAE7DF`, `rx="12"`) titled with bold lead + muted qualifier (e.g., `**Input path** before the model` vs. `**Output path** after the model`).
  - Optional crisp terracotta pill badge perched on the top edge of a zone (`#B83333`, `rx="12"`, white bold text) stating the headline finding.
  - Rounded sky-blue step cards (`#EAF2FB` fill, `#3B76B8` `1.4px` stroke, `rx="9"`) containing a bold 2–3 word title and muted 2-line subtitle, linked by clean thin arrows (`#7A766E`), with neutral stone capsules (`#EAE7DF` + `#9C978B` stroke) for unchanged external components.
  - **Failure Lollipops**: vertical crimson stems (`1.4px`, `#B83B35`) hanging straight down from specific steps to either a **solid crimson dot (`r="5.5"`)** (observed bug/failure) or a **hollow crimson ring (`fill="#FAF9F5" stroke="#B83B35" stroke-width="2"`)** (designed-against / prevented failure), with a crisp 2–3 line concrete caption directly underneath each dot!

### Archetype B — Two-Tier Context Strip + Annotated Time-Series Chart
- **Best for**: Rollout parity curves, latency/error trajectories over time, benchmark convergence, or phased experiments.
- **Structure**:
  - **Top mini-stage** (`#FAF9F5`, `rx="14"`): ultra-compact horizontal pipeline strip highlighting *which exact segment* is measured in green (`#E4F2EC` fill + `#1B7F5C` `1.6px` border) while dimming unmeasured or separately measured parts (`dashed #B8B3A6` box).
  - **Bottom main chart stage** (`#FAF9F5`, `rx="14"`):
    - Clean L-axes (`#6E6B64`, `1px`, NO top/right spines, NO heavy gridlines).
    - Pale emerald area fill (`#E4F2EC`) beneath a bold `2.5px` Forest Emerald (`#1B7F5C`) smoothed/median curve + translucent individual daily dots (`r="3.2"`, `fill-opacity="0.45"`).
    - Large bold anchor values (`15–17px` bold `#1F1E1C`) paired with solid dark anchor dots (`r="4.5"`, `#1F1E1C`) at start, trough, and end points (`24%`, `6.5%`, `99.6%`).
    - Minimalist plain-text callouts with hairline leader pins (`Fixes roll out`, `Two falls from changes on the Rust side`) and a clean legend pill (`#EAE7DF`).
    - **Bottom phase strip** below the x-axis: two rounded horizontal bars (`#EAE7DF` + `#D6D2C7`) showing how the measurement scope or rollout phase shifted over time!

### Archetype C — Coverage / State-Space Dot-Grid Matrix
- **Best for**: Combinatorial explosion, test coverage gaps, sampling bias, lock/key-space contention, or bug clustering.
- **Structure**:
  - Two-column comparison inside one cream-white stage (`#FAF9F5`): left side shows a structural flaw (e.g., coupled/narrow check inside a lavender wrapper `#F2EEFD`), right side shows a large warm putty matrix (`#D6D2C7`, `rx="10"`) filled with an even grid of subtle dots (`#A7A295`, `r="1.8"`).
  - Draw crisp white rounded "islands" with emerald borders (`#FFFFFF` fill, `#1B7F5C` `1.5px` stroke, `rx="7"`) enclosing emerald checked dots (`#1B7F5C`), contrasted against scattered hollow crimson rings (`#B83B35`, `r="3.6"`) representing missed edge cases—plus a bottom directional axis (`simple requests ─────▶ production combines features`).

### Archetype D — Parallel Track Comparison + Checkpoint / Diff Zoom
- **Best for**: Comparing legacy vs. new architectures, partial vs. full rewrites, protocol interleavings, or pinpointing exact divergence points.
- **Structure**:
  - Vertically stacked aligned pipelines (`Partial` vs. `Full`, or `Old` vs. `New`) so corresponding stages align vertically.
  - Mark boundary crossings with crisp solid dark numbered circles (`1`, `2`, `3`) on dashed vertical divider lines—or show green `Same` vs. crimson `First to differ` dots between aligned steps, dropping a clean pointer down to a zoomed-in payload/byte-offset comparison bar!

### Archetype E — Nested Feedback Loops + Dim-and-Focus Zoom Progression
- **Best for**: Multi-timescale control loops, layered architectures, or iterative workflows.
- **Structure**:
  - Three nested rounded white/cream frames (`Inner loop` ⊂ `Outer loop` ⊂ `Memory loop`) anchored to a bottom horizontal timescale arrow (`Under a second` → `Hours or days` → `As corrections come in`).
  - When a subsequent subsection explains one specific loop in depth, **reuse the exact same outer frame geometry and dim the inactive loops (`opacity="0.28"`)** while expanding the active loop with crisp flow nodes and decision labels.

### Archetype F — Small-Multiples Metric Sparklines & Warm Terracotta Bar Charts
- **Best for**: Before/after performance outcomes (CPU, memory, latency) and growth/throughput trends.
- **Structure**:
  - **Small multiples**: 3 side-by-side cream-white cards (`#FAF9F5`, `rx="12"`) inside one warm-stone mat (`#E8E5DC`). Each card displays a muted metric label (`CPU used per request`), a bold headline delta (`about 70% less`), a normalized baseline-100 chart contrasting muted stone (`#D6D2C7`) vs. soft blue (`#7BAAD8`) area fills, a bold black trend line, and a clean vertical delta arrow!
  - **Bar charts**: clean terracotta-orange bars (`#C85A3E`, `rx="1.5"` top corners), crisp whisper horizontal gridlines (`#E8E5DC`), zero vertical gridlines, and bold axis labels.

---

## 4. Technical SVG Craft Rules

- **Standard canvas width**: **`viewBox="0 0 820 H"`** (gives airy proportions matching the `164mm` A4 measure). Always start with the outer warm-stone mat `<rect x="0" y="0" width="820" height="H" fill="#E8E5DC"/>` and place the inner cream-white rounded stage card(s) inset by `14–16px` (`rx="14"`).
- **Typography scale (on `820px` canvas)**:
  - Section / Panel Title: **`13px–14px` Bold** (`#1F1E1C`)
  - Node Title / Bold Callout: **`11.5px–12.5px` Bold** (`#1F1E1C`)
  - Node Subtitle / Axis Label / Legend: **`10.2px–11.2px`** (`#5C5A54` or `#1F1E1C`)
  - Big Chart Anchor Numbers: **`16px–19px` Bold** (`#1F1E1C`)
- **Cross-platform font stack**:
  - Sans: `font-family="Helvetica Neue, Inter, Noto Sans CJK SC, STHeiti, sans-serif"`
  - Mono (when showing code/offsets/SQL): `font-family="Maple Mono NF CN, JetBrains Mono, DejaVu Sans Mono, monospace"`
- **Generous internal padding**: Keep at least `12–16px` horizontal padding inside every rounded box and `16–22px` gutters between zones. Never pack text wall-to-wall.
- **Verify visually**: Always compile via `scripts/build_pdf.py --preview-dir ...` and inspect every rendered page PNG with `read_file` to guarantee zero text clipping, zero overlapping arrows, and balanced warm-stone visual harmony.
