# Editorial Color & 600 DPI Print-Calibrated Diagram Specification

Diagrams in `print-study-pdf` are authored as **standalone SVG** and compiled to **vector PDF** via `rsvg-convert -f pdf`. Every diagram must satisfy two simultaneous standards:
1. **Refined on screen**: calm, publication-grade editorial color harmony.
2. **Engineered for real 600–1200 DPI B&W laser printing**: readable physical font sizes after scaling to A4, unbroken strokes, halftone-clean tints, zero heavy solid dark blocks, and zero information loss when printed in grayscale.

## 1. Visual Principle: Mechanism First, Concrete Signal Only

- Represent **topology, causality, flow direction, boundaries, proportions, and state transitions** spatially.
- Put hard signal inside diagrams: real module/service/protocol names, concrete thresholds/latencies/formulas, payload schemas, state labels, and decision outcomes (`✓` / `✗`).
- **Zero hollow conceptual boxes**: never draw abstract buzzword diagrams made of vague labels such as `核心引擎`, `智能调度层`, `能力中台`, `数据闭环`, or `价值赋能` without real identifiers, numeric bounds, or concrete branching conditions. If a diagram cannot be populated with specific names, numbers, or state transitions, **omit the diagram completely**.
- Fail-test: if removing borders and fills leaves a plain bullet list—or if swapping the topic name leaves the diagram unchanged—redesign it as a genuine domain-specific structural graphic, or drop it.

## 2. Print-Calibrated 3-Hue Editorial Palette

Laser printers use 1-bit halftoning: colors lighter than 94% luminance vanish or speckle, while colored text lighter than ~35% luminance prints fuzzy/dithered. Every token below is luminance-calibrated for real paper:

| Semantic Role | Text / Stroke (`L <= 34%`) | Halftone-Safe Wash (`L ~ 90–93%`) | Usage |
| :--- | :--- | :--- | :--- |
| **Primary Structure (Oxford Navy)** | `#16325B` (`L~20%`) | `#E6EDF5` (`L~91.5%`) | Zone headers (light wash + `2.4px` top Navy bar), primary flow, core borders |
| **Target / Verified (Deep Teal)** | `#165B63` (`L~32%`) | `#E6F2F3` / `#D8ECEE` | Matched/visible nodes, target leaves, memory/cache hits |
| **Blocked / Risk (Deep Rust)** | `#8F301B` (`L~27%`) | `#F7EAE6` (`L~92%`) | Blocked paths, conflicts, future/invalid states, latency bottlenecks |
| **Neutral Ink & Borders** | `#111827` / `#273449` / `#475569` | `#EEF1F5` / `#F8FAFC` | Labels, secondary arrows; structural borders use `#94A3B8` (`L~65%`, never pale `#E2E8F0`!) |

### Anti-Heavy-Ink Rule (Mandatory)
- **NEVER** draw wide solid black or dark-filled header banners, boxes, or large bars.
- Style zone headers with a **light wash (`#E6EDF5`) + `2.4px` top Oxford Navy bar + bold Navy text**.
- Dark inverted fills are allowed **only** on tiny micro-badges (`<= 18x18px` step indices `1, 2, 3` or compact status pills).

## 3. Physical Print Scale & Typography Floor (Critical!)

On compact A4 (`left=18mm, right=16mm`), printable width is `176 mm = 499 pt`.
- **Standard canvas width**: **`viewBox="0 0 700 H"`** (scale `0.713 pt/px`) or **`viewBox="0 0 640 H"`** (scale `0.78 pt/px`). Avoid oversized `900+ px` canvases that shrink text below readable paper sizes.
- **Physical font floor (`>= 6.6–7.0 pt` printed on paper)**:
  - On a `700px` canvas:
    - Zone headers: **`11.0px–11.5px` Bold** (`~8.0 pt` physical)
    - Primary node labels: **`9.8px–10.5px` Bold** (`~7.2–7.5 pt` physical)
    - Metrics / code / legend: **`9.2px–9.8px`** (`~6.6–7.0 pt` physical — **never below `8.9px`!**)
- **Minimum safe stroke width**: **`>= 0.9px`** (`~0.64 pt` physical) on a `700px` canvas so 600 DPI laser printers never drop hairlines.
- **Font stacks** (list cross-platform sans/mono fonts with CJK coverage so both `rsvg-convert` and `cairosvg` resolve glyphs with full `ToUnicode` embedding across macOS, Linux, and Windows):
  - Labels: `font-family="Noto Sans CJK SC, STHeiti, Inter, Helvetica Neue, sans-serif"`
  - Code / metrics: `font-family="Maple Mono NF CN, JetBrains Mono, DejaVu Sans Mono, monospace"`

## 4. Redundant Non-Color Encoding (Zero Information Loss in B&W)

Always pair hue with at least one non-color visual channel:
- **Stroke weight & dash**: solid `1.6px` primary path vs dashed `4,2` (`1.3px`) backtrack/blocked path vs dotted `2.5,2.5` (`0.9px`) boundary lines.
- **Vector `<pattern>` textures** (calibrated for laser clarity):
  - Diagonal hatch: `#A65543` (`1.15px`) on `#F7EAE6` background (with white `0.92` opacity text halo behind any overlaid text).
  - Dot stipple: `#64748B` (`r=0.95`) on `#EEF3F8` background (with white `0.94` opacity text halo).
- **Explicit symbols & arrowheads**: pair states with `✓`, `✗`, `★`, and filled vs hollow arrowheads.
