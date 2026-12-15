# Clean Modern Vector Diagram & Data Chart Specification

Diagrams and charts in `print-study-pdf` are authored as **standalone vector SVG** (or exported as vector SVG/PDF from plotting tools such as `mint`, Matplotlib, or ggplot2) and compiled to **lossless vector PDF** via `rsvg-convert -f pdf`. Every figure is designed for **crisp high-DPI digital reading and effortless annotation**—modern, airy, and refined (think **Apple Design, Nature Reviews, Edward Tufte, and Stripe Clean Docs**), without flashy gradients, heavy dark banners, drop-shadow clutter, or noisy hatch/stipple fills.

---

## 1. Visual Principle: High Signal, Zero Buzzword Clutter

- Represent **architecture, causality, flow direction, state transitions, boundaries, and quantitative comparisons** spatially.
- Populate every node, axis, and bar with hard signal: real module/service/protocol names, concrete thresholds, latencies, formulas, payload schemas, and explicit outcomes (`✓` / `✗`).
- **Zero hollow conceptual boxes**: never draw abstract boxes filled with empty labels such as `核心引擎`, `智能调度层`, `能力中台`, `数据闭环`, or `价值赋能`. If a box cannot name a concrete component, number, or condition, redesign or omit it.
- **Direct labeling over legend chasing**: label bars, branches, and zones directly so readers absorb the graphic immediately without bouncing back and forth to a legend.

---

## 2. Calm, Harmonious Digital Palette (Matched to `print-study.sty`)

Use whisper-light pastel fills paired with refined muted accent borders and crisp dark charcoal typography (`#18202C`). Never use heavy dark solid header banners, garish neon fills, or noisy diagonal hatch/dot-stipple patterns.

| Semantic Role | Accent / Text / Stroke | Whisper-Light Fill | Subtle Border | Usage |
| :--- | :--- | :--- | :--- | :--- |
| **Steel Blue (Primary Flow)** | `#1E3A5F` / `#2B5B9E` | `#F4F7FB` | `#CBD8E8` | Root/active nodes, primary flow arrows, decision steps, baseline bars |
| **Sage Teal (Verified / Hit)** | `#1D6B73` | `#F3FAFA` / `#E3F4F4` | `#7CC0C4` | Matched/visible states, cache hits, optimal paths, target metrics |
| **Warm Ochre (Concurrent / Caution)** | `#9A5B13` | `#FDFBF6` | `#DFC48C` | Concurrent/pending states, intermediate tiers, queues, warm paths |
| **Muted Crimson (Blocked / Risk)** | `#A63437` / `#C4494D` | `#FDF7F7` / `#F7E4E5` | `#E2B8BA` | Blocked paths, conflicts, future/invalid states, latency bottlenecks |
| **Neutral Ink & Surfaces** | `#18202C` / `#3B4758` / `#64748B` | `#FFFFFF` / `#F8FAFC` / `#F1F5F9` | `#D5DCE6` / `#E5E9F0` | Pure white canvas (`#FFFFFF`), soft `#F1F5F9` panel headers, crisp neutral text |

---

## 3. Clean Vector Craft & Geometry

### Canvas & Typography Scale
- **Recommended canvas width**: **`viewBox="0 0 820 H"`** or **`viewBox="0 0 800 H"`** for airy, legible proportions inside the `168mm` A4 body width.
- **Outer canvas**: pure `#FFFFFF` background with `10–12px` outer margin so the figure blends seamlessly onto the white page without creating an extra box frame.
- **Typography scale (on an `820px` canvas)**:
  - Panel Header Title: **`12.0px–12.5px` Bold** (`#18202C` on soft `#F1F5F9` header strip with a small `3.5px` colored accent dot)
  - Primary Node Title: **`10.5px–11.2px` Bold**
  - Code / Metrics / Sublabels: **`9.6px–10.6px`**
  - Edge Labels & Legend: **`9.4px–10.2px`**
- **Cross-platform font stacks**:
  - Labels: `font-family="Noto Sans CJK SC, STHeiti, Inter, Helvetica Neue, sans-serif"`
  - Code / Metrics: `font-family="Maple Mono NF CN, JetBrains Mono, DejaVu Sans Mono, monospace"`

### Clean Rounded Geometry & Routing
- **Refined corner radii**: `rx="8"` for outer panels, `rx="5"`–`6"` for inner cards/nodes, `rx="3"`–`4"` for status tags and chart bars.
- **Flush light panel headers**: Draw a top-only rounded `<path>` (`M x+r,y H x+w-r Q x+w,y x+w,y+r V y+h H x V y+r Q x,y x+r,y Z`) filled with `#F1F5F9` and separated from the white panel body by a `1px` `#E2E8F0` bottom hairline.
- **Zero drop-shadow clutter**: Keep vectors crisp, flat, and razor-sharp (`100%` vector paths and text) so figures look publication-clean at any zoom level and never distract from reader annotations.
- **Smooth connectors**:
  - Use orthogonal paths with rounded elbows (`Q` quadratic turns) or smooth cubic Bezier curves (`C`) rather than jagged sharp polylines.
  - Keep strokes refined: `1.5px–1.7px` for primary paths, `1.4px` dashed (`4,2.5`) for backtrack/blocked paths, `1.0px` (`#D5DCE6`) for panel frames, and `1.1px` dotted (`3,3`) for subtle alignment guides.

---

## 4. Quantitative Data Charts (Benchmarks, Economics & Trends)

Whenever a document presents numeric comparisons (latency percentiles, throughput scaling, cost structure, funnel conversion, timeline milestones), include a **clean publication-grade vector chart**:

- **Chart craft rules**:
  - **Zero chartjunk**: remove top and right spines; use whisper-light `#E5E9F0` horizontal guide rules; never use 3D effects or heavy frames.
  - **Direct value labels**: print exact values (`0.05 ms`, `0.25 ms`, `8.0 ms`, `35%`) directly beside bar ends or line points in bold monospace/sans.
  - **Calm semantic color coding**: highlight optimal/target series in Sage Teal (`#1D6B73`), baseline/primary series in Steel Blue (`#2B5B9E`), bottlenecks/regressions in Muted Crimson (`#C4494D`), and context series in Slate (`#94A3B8`).
  - **Two authoring workflows**:
    1. **Hand-crafted Vector SVG** (ideal for crisp horizontal bars, latency comparisons, waterfall/funnel breakdowns, and architecture diagrams with embedded mini-charts).
    2. **Chart CLI / Plotting Script (`mint`, Matplotlib, ggplot2)**: for statistical plots, multi-series time series, scatter plots, or heatmaps, export directly to vector `.svg` or `.pdf` using matching hex tokens and embed via `\studyfigure`.

---

## 5. Pre-Flight Checklist for Every SVG Figure

Before finalizing a document:
1. Compile via `scripts/build_pdf.py --preview-dir ...` and inspect the rendered PDF page PNG visually via `read_file`.
2. Confirm **zero text overflow or clipping** inside rounded boxes (keep `>= 10–14px` horizontal padding inside every node).
3. Confirm **zero overlapping arrows and labels** and generous whitespace between panels (`>= 16px` gutters).
4. Confirm calm, cohesive visual weight matching the clean gallery-white page.
