---
name: print-study-pdf
description: >-
  Generate polished, publication-grade A4 digital PDFs modeled on Anthropic
  Research's monograph aesthetic (`working-with-ai`) using LaTeX (KOMA-Script +
  Tectonic/XeLaTeX) and warm-stone vector SVG diagrams & charts (composable
  with `diagram`). Defaults to natural, direct Chinese prose—strictly banning
  AI-flavor clichés and English-to-Chinese translationese (拒绝 AI 味和翻译腔)—paired
  with Chinese SVG diagrams (keeping standard English technical terms intact).
  Switches BOTH PDF prose and SVG diagrams to English ONLY when the user
  explicitly asks for English (e.g., `use english`), using plain, precise,
  easy-to-read English with exact technical terms. Diagram language always
  matches the PDF language. Built purely for high-DPI screen reading and
  effortless reader annotation (Zotero/PDF highlights & drawn boxes): warm
  ivory digital canvas (#FAF9F5), warm charcoal ink (#141413), subtle Anthropic
  Clay (#D97757) accents, generous reading margins (28mm L/R), zero noisy
  callout boxes or cold-blue chrome, and rounded warm-stone storytelling
  diagrams following a 6-stage engineering-narrative arc—where every diagram is
  true visual-spatial encoding producing a concept from another visual angle,
  NEVER text-in-boxes or prose repackaged inside rectangles (图是可视化的体现，不是文字的堆砌，是另一个可视化的角度产出概念，不是把文字换一个方式表达).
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
   - **Zero AI-flavor clichés**: Never write「综上所述」「总而言之」「值得注意的是」「不仅如此」「此外，需要强调的是」「显而易见」「从本质上讲」「犹如一把双刃剑」「在当今快速发展的……背景下」「让我们深入探讨」「不可或缺」「赋能」「抓手」「闭环」「打通」「全面提升」「显著优化」「核心引擎」.
   - **严禁五类“味最冲”的中文大模型套路（必查必删）**：
     - **严禁三字/四字打油诗口诀排比**：如「怎么接 / 怎么控 / 怎么兜 / 怎么落」「定规矩 / 管准入 / 控数据 / 兜异常」「建机制 / 补短板 / 兜底线」——直接写具体工程名词或职责（如「契约与 Schema 校验」「权限与风险裁决」），绝不为了押韵工整硬凑三字口诀。
     - **严禁「口诀（括号再解释）：」机械列表模板**：禁止每一条 bullet 都写成 `定规矩（契约与 Schema）：...` / `管准入（身份、权限与风险）：...` 这种括号复述壳。
     - **严禁廉价科普拟人比喻**：禁止「如果把大模型比作大脑、把业务系统比作工具间/手脚、把某层比作桥梁/守门员/总控台」这类科普腔，直接说清真实架构边界与调用链路。
     - **严禁教练式导读废话与章节剧透**：禁止「在正式展开技术细节之前，先用最直白的话说明……」「第 1–4 章解决……第 5–6 章解决……」「接下来从四个维度拆解……」，删掉全部铺垫直接进正题。
     - **严禁滥用「不是 X，而是 Y」抬语气假对比**：除非在纠正真实工程误解，否则直接正面说明系统做什么。
   - **Zero translationese (严禁翻译腔)**:
     - Cut English-syntax calques: no「当……的时候」「通过……的方式」「被……所……」「进行了一个……的操作」「提供了……的能力」「具有……的特性」「做出……的决定」「作为一个……」「这导致了……的发生」「在……方面表现出……」.
     - Cut stacked「的」chains (e.g.,「基于……的用于……的……机制」)—break them into two crisp clauses with concrete verbs.
   - **Target Chinese voice**: Write like a senior systems engineer walking a sharp peer through a production breakdown—short sentences, concrete grammatical subjects (`InnoDB`、`Purge 线程`、`Next-Key 锁`, not vague「系统」or「它」), direct active verbs (`卡死`、`回表`、`加锁`、`腰斩`、`退化为全表扫描`), hard facts first, natural mixed English tech terms without awkward literal translation.
   - **段落节奏铁律（既不要 AI 味列表刷屏，也严禁超长“砖块段”）**：
     - **严禁超长“砖块段”（Anti-Wall-of-Text）**：反 AI 味列表**绝不等于把整节文字揉成密不透风的超长一大段**。A4 屏读版心（`154mm` 约 38–40 字/行）下，中文正文每段应控制在 **70–150 字（2–4 句、约 2.5–4.5 行）**，硬上限 **≤ 190–220 字（≤ 5–6 行）**；英文每段 **45–95 词（3–5 行）**，硬上限 **≤ 120–140 词**。只要一段超过 5 行，必须在自然逻辑节拍处拆段！
     - **一段一意，长短交错（One Beat Per Paragraph）**：每段只推进一个独立动作（例如：第 1 段摆出故障现象与量化数据，第 2 段拆解底层机制，第 3 段给出取舍或适用边界），穿插 1–2 行的短句定调/转折段制造阅读呼吸感，绝不把背景、现象、根因、方案、边界全堆进同一段。
     - **克制使用列表（Anti-Bullet-Soup）**：不要把正常因果叙述硬拆成满屏 `- **概念A**：…… - **概念B**：……` 的 AI 清单腔；`itemize` 只用于真正并列的离散条目（3–5 项硬约束、配置项、故障边界，每条 1–2 句、≤ 80–120 字），且全篇避免连续多节刷列表。

3. **Warm Ivory Digital Canvas (`#FAF9F5`) — Built for Comfortable Reading & Zotero Annotation**
   - **Zero noisy callout boxes, zero heavy dark banners, zero cold-blue chrome, and zero drop shadows on prose.**
   - Every page defaults to Anthropic Research's **Warm Ivory digital paper (`#FAF9F5`)** (`[white]` / `[print]` available for physical paper printing) with **Warm Charcoal serif prose (`Songti SC` Bold—never Black—/ `Noto Serif CJK SC SemiBold` + `Charter`, `#141413`)**, generous editorial reading margins (`28mm` L/R, `23mm` T/B, `154mm` body), and clean sans headings (`PingFang SC` / `Noto Sans CJK SC` + `Helvetica Neue`, `#141413`) with monospace muted indices (`01`, `02`, `#73726C`) and zero colored section underlines.
   - Quiet warm-oatmeal surfaces (`#F5F4ED` / `#F0EEE6`) replace cold gray-blue for tables, code blocks, and inline code chips (`\codeinline` uses warm `#262624` ink on `#F0EEE6`—reserve `\codeinline` strictly for real commands/config keys/identifiers, not plain system names like `PathGuard` or `Landlock`, to avoid visual fragmentation).
   - Over 95% of every page stays serene warm ivory so the reader's own yellow/green/pink Zotero highlights, underlines, and hand-drawn boxes stand out effortlessly without glare.

4. **配图第一铁律：图是可视化的体现，不是文字的堆砌（Visual Perspective, NEVER Text-in-Boxes）**
   - **从另一个可视化角度产出概念，绝不是把正文文字换个框再表达一遍**：文字负责线性推导与因果论证，图必须用**空间与几何编码**提供正文文字给不了的直觉视角——包括**二维坐标/象限位置**（如变更深度 vs. 业务价值）、**尺度与比例**（柱长/气泡面积/分流占比，如 `80%` 轻轨旁路 vs. `20%` 重算、`17×` 月费压缩）、**拓扑与硬边界**（分叉、隔离墙、层级包含、挂在具体链路节点上的故障棒棒糖）、**纵向对齐差分**（平行轨一眼看出首次分叉点）、**密度与盲区**（点阵覆盖岛 vs. 漏测空间）或**嵌套多时间尺度环**。
   - **严禁「文字套壳 / PPT 框墙」反模式**：禁止把正文里的三四段话或几条 bullet 直接塞进三列等宽矩形卡片里当成“配图”——如果读者仍要逐行把框里的句子从头读到尾才能明白结论，那只是“加了边框的文字排版”，不是可视化，必须推翻重画（或者干脆用正文/表格，绝不凑数画框墙）。
   - **眯眼去字检验（Squint / Blur Test）**：把图里的字模糊掉或直接拿掉，仅凭形状、大小、位置、边界墙、颜色对比和箭头走向，2 秒内是否仍能看懂核心论点？如果模糊后只剩“几个一样大的方块堆满灰字”，判定不合格，立刻改用真正的视觉编码重构。
   - **图内文字只做锚点，不做段落**：节点只保留极短锚点词（2–6 字）+ 硬数字/单位（如 `347 ms`、`80%`、`14–17×`），单张小卡禁止堆 3–4 行完整解释句；因果解释交给正文和图注。
   - **严禁图顶部冗余文字头（Zero Redundant SVG Header — 绝对禁止三件套）**：PDF 图下方已有 LaTeX `\studyfigure` 的 `图 X` 编号与完整图注，因此 SVG 顶部暖石外衬中：
     - **严禁**写 `FIG 04 · ENGLISH KICKER` / `FIGURE X` 等重复编号或全大写英文眉标；
     - **严禁**在图标题下方再塞一整行解释性副标题 / 摘要句（与下方 `图 X` 图注重复，显得啰嗦且挤压画布）；
     - **严禁**写超长冒号拼接标题（如 `XX 生命周期：A、B 与 C`）。
     - **PDF 图顶部二选一**：**默认采用「零标题纯净画框（Headerless Mat）」**——四周均匀 `14–16px` 圆角暖石外衬 `#E8E6DC` 直接包裹 `#FAFAF8` 内舞台，标题与说明全部交由下方 `图 X` 图注承担；仅在强数据结论图（如散点图、柱状图）确需一眼亮观点时，才允许在外衬顶部保留**唯一一行极短居中结论句**（中文 ≤ 14 字 / 英文 4–8 词），且**上方绝无 `FIG XX` 眉标、下方绝无副标题说明句**。
   - **Anthropic `working-with-ai` 暖石画廊规范（与 `diagram` 统一）**：
     - 与 `#FAF9F5` 纸底形成三层暖调层次：**圆角暖石外衬 `#E8E6DC`（`rx="14"`）**（默认四周等距无冗余顶栏；若放单行短结论句则留 `46–48px` 单行顶栏）→ **清透暖白圆角内舞台 `#FAFAF8`（`rx="12"`）** → **无描边浅色带**（`#F7EDE8` / `#E7EEF6` / `#EDF3EE` / `#F2F0E8`）与发丝线（`#D8D5CB`）。
     - **单图 `≤ 2` 个有机强调色 + 暖灰阶**：Anthropic 陶土橘 `#D97757`、钴蓝 `#3987E5`、无花果/柔陶红 `#C46686`/`#C45746`、鼠尾草绿 `#5E8A6A`；禁用高饱和亮紫胶囊和重底血红药丸；图内最小字号 `≥ 10.2px`。
     - **图内语言与 PDF 正文一致**（默认中文 + 标准英文技术词；仅 `use english` 时全英文）。6 类视觉原型详见 [diagram-spec.md](./references/diagram-spec.md) 与 `diagram` skill。

5. **标题精炼铁律：文档标题与正文各级标题严禁过长（Concise, Scannable Headings — Never Summary-Stuffed）**
   - 对标 Anthropic `working-with-ai`（如 *Top-down automation*、*Broadening roles*、*Building common infrastructure*），**标题只负责定位“这一节讲什么”，绝不把整节摘要、日期、工单号、报错名和三四个关键词串烧塞进标题**，确保在正文和 Zotero 左侧目录栏里都能一眼扫完、不折行、不截断：
     - **文档主标题（`\studytitle`）**：中文建议 **10–18 字**（上限 ≤ 22 字；英文 4–9 词），简洁点题；范围、版本号、阶段演进与核心指标统一放到 `\studysubtitle`，绝不把副标题塞进主标题。
     - **一级章节标题（`\section`）**：中文 **4–12 字**（上限 ≤ 14 字；英文 2–6 词）。
     - **二级小节标题（`\subsection`）**：中文 **4–12 字**（上限 ≤ 15 字；英文 2–6 词），只聚焦单一主题。
     - **三级标题（`\subsubsection`）**：中文 **4–10 字**。
   - **四类绝对禁止的长标题反模式**：
     - **严禁「冒号串烧体」**（❌ `进程内委派为什么撑不住：Moss V3 的路由抽象与 5/31 压测现场` → ✅ `进程内委派为什么撑不住`）
     - **严禁「顿号多段罗列体」**（❌ `把状态交给数据库：Moss V5 AgentRun、Fencing 状态机与报告契约` → ✅ `把状态交给数据库`）
     - **严禁把日期、工单号、长数字与报错名堆进标题**（❌ `07/30 血坑：HPA 缩容误杀与 SIGTERM 漏排空 AgentRunWorker` / `Wufan 的两记当头棒喝：77,581 条观测盲区与 g-7160081319 误判` → ✅ `HPA 缩容误杀与优雅排空` / `Wufan 的观测盲区`；日期、数字与工单号全部放进正文首句！）
     - **严禁情绪化标题党词**：禁止在标题中写「血坑」「当头棒喝」「硬核」「全景深潜」「终极指南」，保持冷静克制的工程专论口吻。
   - **PDF 文件名与 Zotero 标题必须带不可变创建日期前缀（`YYYY-MM-DD `）**：
     - 输出 PDF 文件名与入库 Zotero 的 `--title` **统一加首次创建日期前缀**，格式：`YYYY-MM-DD <简洁标题>.pdf`（例如 `2026-12-23 企业级 Agent 沙箱的三代演进.pdf`）；正文封面大标题 `\studytitle` 仍保持干净无日期（眉标与页脚已有日期）。
     - **后续修订 / 覆盖更新时严禁修改这个日期前缀**：该前缀永久表示文档的**首次创建日期**，后续无论哪天修订都必须沿用原创建日期（如需记录最近更新时间，仅在正文 `\studymeta` 中补充 `创建：2026-12-23 · 更新：2026-12-28`）。

6. **顶部核心结论区（`leadbox`）铁律：简短分段、直给核心结论与观点（Crisp Multi-Paragraph Takeaway — Never a Wall of Text or Syllabus）**
   - **严控总长度**：总字数控制在 **70–130 中文字符（约 4–6 行）**，最多不超过 7 行；绝不写成十几行、三四百字的密集大段文字墙。
   - **必须拆成 2–3 个极短段落（每段 1–2 句、1–2 行），易于 5 秒扫读**：
     - 第 1 短段：**核心结论 / 中心观点**——一句话直接定调（可用简短粗体词眼提亮，如 `\textbf{核心结论：}...`）；
     - 第 2 短段：**关键机制与硬结果**——用 1–2 句锚定最硬的数据或架构取舍；
     - 第 3 短段（可选）：**底线判断 / 适用边界**——1 句点明不可突破的红线或适用条件。
   - **两类绝对禁止塞进 `leadbox` 的冗余内容**：
     - **严禁泛泛背景铺垫**（❌「大模型本身只能生成文本，真正让数字员工干活的是工具层……」——常识铺垫留给正文或直接删掉）；
     - **严禁写成目录流水账**（❌「本文系统定义……全篇自顶向下依次回答十个核心问题：A；B；C；……；以及 J」——严禁在 `leadbox` 里用分号串烧章节提纲！读者需要的是**结论和观点**，不是“本文即将介绍什么”）。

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
- Build & visual-QA pipeline: [build_pdf.py](./scripts/build_pdf.py) (`--strict` hard gate + `qa-manifest.json`)
- Static quality-gate linter: [lint_monograph.py](./scripts/lint_monograph.py) (checks `.tex`, `figures/*.svg`, filename prefix, headings, leadbox, AI-flavor patterns)
- Warm-stone diagram & chart spec: [diagram-spec.md](./references/diagram-spec.md)
- Component & typography reference: [typography-and-components.md](./references/typography-and-components.md)
- Reference examples:
  - [sample-study-note.tex](./examples/sample-study-note.tex) — Flagship default Chinese monograph (`[study]`) paired with 3 plain-English warm-stone SVG figures
  - [sample-en-margin.tex](./examples/sample-en-margin.tex) — Explicit English monograph (`[en,margin]`) in Tufte sidenote layout

## Layout & Language Options

Pass options to `\usepackage[...]{print-study}`:

| Option | Purpose | When to Use |
| :--- | :--- | :--- |
| `study` *(default)* | Airy single-column editorial reading column (`154mm` body; `28mm` L/R, `23mm` T/B) | Default for monographs, architecture breakdowns, and deep Zotero annotation |
| `compact` | Higher-density single-column layout (`172mm` body; `19mm` L/R, `19mm` T/B) | Dense technical specs and multi-table comparisons |
| `margin` | Wide-margin Tufte sidenote layout (`134mm` body + `58mm` right note column) | Essays with explicit `\sidenote` commentary alongside prose |
| `twocol` | 2-column executive layout (`16mm` margins, `7.5mm` gutter) | Compact multi-topic reference briefs |
| `ivory` *(default)* | Warm Ivory digital canvas (`#FAF9F5`, Anthropic Research style) | Default for high-DPI screen & Zotero reading |
| `white` / `print` | Pure white paper (`#FFFFFF`) | Physical paper printing |
| `zh` *(default)* | Chinese prose (`xeCJK`, `图`/`表` labels) + Chinese SVG figures | **Always use by default** unless user says `use english` |
| `en` | Pure English prose (`Figure`/`Table` labels) + English SVG figures | **Use ONLY when user explicitly specifies `use english`** |

---

## Deterministic 6-Stage Quality-Gated Pipeline (端到端质量门禁流水线)

> **Composable pipeline:** `tech-narrative` (facts & narrative) + `diagram` (true visual SVG) + `humanizer-zh` (final de-AI pass) → `lint_monograph.py` + `build_pdf.py --strict` (automated hard gate) → **Independent Stage-5 Review** → `zmind` archival. **Never skip a gate.**

### Stage 1: Blueprint & Fact Lock (Before Writing `.tex` or `.svg`)
1. **Confirm Language & Immutable Creation-Date Filename**: Default to **Chinese prose + Chinese SVG figures** (`\usepackage[study]{print-study}`). Lock the output filename immediately as `YYYY-MM-DD <concise-title>.pdf` (using the original creation date when revising an existing PDF—never overwrite it with today's date).
2. **Inventory All Concrete Details**: List every hard fact, number, threshold, named system/tool/company, bug example, config/SQL, and failure mode—zero loss of concrete detail.
3. **Structure Short, Scannable Headings**: Map the 6-stage arc into 3–5 `\section`s. Keep `\studytitle` `10–18` CJK chars (`<= 22`), `\section` / `\subsection` `4–12` CJK chars—zero `XX：A、B与C` colon-chains, zero dates/ticket IDs/clickbait in headings.
4. **Plan 2–4 Visual-First Figures (Never Text-in-Boxes)**: For each turning point, lock a **distinct visual-spatial angle** (proportion bars, 2D trade-off space, traffic fork/bypass, isolation wall, dot-grid coverage gap, aligned track diff)—NEVER summary cards repeating prose bullets.
5. **Keep Prose Box-Free**: No colored prose callout boxes or KPI card strips; let serif prose, bold run-in sentences, clean lists, and warm-stone figures carry visual rhythm.

### Stage 2: Author Warm-Stone SVGs & `.tex` Draft
1. **Author `figures/*.svg`** following `diagram` and [diagram-spec.md](./references/diagram-spec.md):
   - Rounded `#E8E6DC` outer mat (`rx="14"`), **headerless symmetric `16px` padding by default in PDFs** (zero `FIG XX` eyebrows, zero subtitle sentences; at most 1 short `<= 14`-char headline only on standalone data charts) → `#FAFAF8` inner stage (`rx="12"`) → borderless soft tint bands → `<= 2` organic accents per figure (`#D97757`, `#3987E5`, `#C46686`, `#5E8A6A`), readable labels `>= 10.2px`.
   - Validate SVGs early with `python3 <diagram-skill>/scripts/render_diagram.py ./figures/ -f pdf --strict`.
2. **Write `.tex`** using [document-template.tex](./templates/document-template.tex) (or `-en.tex` only on `use english`):
   - Keep `leadbox` to **2–3 short crisp takeaway paragraphs (70–130 CJK chars, ~4–6 lines)**—never a wall of text or semicolon chapter catalog.
   - **Keep body paragraphs breathable (70–150 CJK chars / 2–4 sentences / ~2.5–4.5 lines; hard ceiling ≤ 220 chars)**—one logical beat per paragraph, alternating medium analytical paragraphs with crisp 1–2 line punchy pivots; avoid both giant 8–12 line walls of text AND heavy AI bold-colon bullet lists.
   - Never wrap `codeblock` inside `minipage` (breaks `tcolorbox` pagination).
   - Embed figures via `\studyfigure[0.99\linewidth]{figures/fig1.pdf}{\textbf{一句话核心结论。} 补充说明。\label{fig:1}}`.

### Stage 3: Mandatory Final De-AI & Paragraph-Pacing Pass (编译前独立去 AI 味与段落呼吸感过筛)
Before running the build, run a dedicated de-AI + pacing pass across the full `.tex` prose (applying `humanizer-zh` principles; preserving 100% of facts, numbers, code, and terms):
- **Split every wall-of-text paragraph (`> 5` visual lines / `> 175–220` CJK chars)** at its natural logical beat (symptom → mechanism → consequence/boundary) so every page feels airy and scannable, while **NOT** turning narrative prose back into AI-flavor bullet checklists.
- Strip **3/4-char rhyming slogan parallelisms** (`怎么接/控/兜/落`, `定规矩/管准入/控数据/兜异常`) and **`口诀（括号解释）：` bullet templates**.
- Strip **cheap anthropomorphic metaphors** (`把大模型比作大脑 / 工具间 / 手脚 / 桥梁`).
- Strip **meta-coaching preambles & chapter spoilers** (`在正式展开技术细节之前，先用最直白的话说明……`, `第 1–4 章……`).
- Cut **gratuitous `不是 X，而是 Y`** contrasts, AI clichés (`赋能/抓手/闭环/显著优化`), and translationese calques.

### Stage 4: Hard-Gate Build, Lint & Preview Pipeline (`build_pdf.py --strict`)
Run the automated build pipeline (verify new host once with `--check-env`):

```bash
python3 <skill-dir>/scripts/build_pdf.py \
  /tmp/print-study-<slug>/monograph.tex \
  -o "./YYYY-MM-DD <concise-title>.pdf" \
  --preview-dir /tmp/print-study-qa \
  --strict
```

This single command enforces **4 automated sub-stages**:
1. **Static Hard Gate (`lint_monograph.py`)**: validates `YYYY-MM-DD ` filename prefix, heading lengths & anti-colon-chain, `leadbox` length & anti-syllabus, **body paragraph length ceiling (anti-wall-of-text) & anti-AI-bullet-soup guard**, deterministic AI-flavor / slogan-bullet checks, `minipage+codeblock` guard, and SVG craft (zero `FIG XX`, zero multi-line top header, rounded mat, font floor, text-density warning). **Any `[ERROR]` aborts immediately (exit 2)—fix and re-run.**
2. **Vector SVG → PDF** (`rsvg-convert -f pdf` / `cairosvg`).
3. **LaTeX Compilation** (`tectonic` / 2-pass `xelatex`).
4. **150 DPI Per-Page PNGs + `qa-manifest.json` + PDF Preflight** (A4 geometry, 100% embedded fonts + ToUnicode).

### Stage 5: Independent Visual & De-AI Review Gate (盲审质检与返修闭环)
To prevent drafter blind spots, **prefer delegating Stage 5 to a fresh read-only `research` subagent** (handing it `<preview-dir>/qa-manifest.json` and all `page-*.png` paths); if reviewing in-session, inspect **every** `page-*.png` with `read_file` strictly against the 5 pass/fail gates:
1. **Final De-AI & Paragraph Rhythm Gate**: spot-check cover, `leadbox`, every section opening, body paragraphs, and lists—**zero 7+ line wall-of-text bricks (body paragraphs stay ~2.5–5 lines with comfortable breathing room)**, zero AI bold-colon bullet soup, zero 3/4-char slogan bullets, zero `口诀（括号）：` shells, zero brain/toolbox metaphors, zero coaching preambles, zero AI clichés or translationese.
2. **True Visualization Gate (Squint/Blur Test)**: blur each figure's text—confirm geometry alone (proportions, coordinates, forks, walls, alignment, dot density) conveys a distinct visual concept, NEVER prose packed into rectangular boxes.
3. **Zero Redundant SVG Header Gate**: zero `FIG XX` eyebrows, zero multi-line title+subtitle headers duplicating the LaTeX `图 X` caption below.
4. **Leadbox, Heading & TOC Brevity Gate**: `leadbox` is 2–3 airy short paragraphs (4–6 lines); title and all `\section`/`\subsection` stay crisp and TOC-scannable.
5. **Layout & Pagination Hygiene**: warm ivory `#FAF9F5` harmony, zero clipped/overlapping labels (`>= 10.2px`), no orphan headings, no 3-line trailing tail page, clean quiet footer (`short title` + `1/N`).

> **Fix-and-reloop rule:** If Stage 5 flags any defect, fix the `.tex` or `figures/*.svg`, re-run **Stage 4 (`build_pdf.py --strict`)**, and re-verify the changed pages before Stage 6.

### Stage 6: Archive PDF & Native Sources to Zotero (`zmind` Provenance Loop)
Always archive both the compiled PDF **and** its native LaTeX + SVG sources (`~/Zotero/mind-sources/`, indexed by `~/Zotero/mind-sources/index.json`) via `zmind` so future updates can edit the original `.tex` and `figures/*.svg` directly without rewriting from scratch. Both the PDF filename and `--title` **must carry the immutable creation-date prefix `YYYY-MM-DD `** (e.g., `2026-12-23 企业级 Agent 沙箱的三代演进`):

```bash
# On the Zotero host (1001): import PDF and archive native .tex + figures/*.svg in one command
zmind item import "./YYYY-MM-DD <concise-title>.pdf" \
  --collection "<target-collection>" \
  --title "YYYY-MM-DD <concise-title>" \
  --source-dir "/tmp/print-study-<slug>"

# On a remote build machine (e.g. 1002/1003 -> 1001 over SSH):
# MUST transfer BOTH the compiled PDF and its native .tex + figures/*.svg directory together!
scp -r /tmp/print-study-<slug> 1001:/tmp/pdf-incoming-<slug>
scp "./YYYY-MM-DD <concise-title>.pdf" "1001:/tmp/pdf-incoming-<slug>/YYYY-MM-DD <concise-title>.pdf"
ssh 1001 '~/bin/zmind item import "/tmp/pdf-incoming-<slug>/YYYY-MM-DD <concise-title>.pdf" \
  --collection "<target-collection>" \
  --title "YYYY-MM-DD <concise-title>" \
  --source-dir "/tmp/pdf-incoming-<slug>" && rm -rf "/tmp/pdf-incoming-<slug>"'
```

When asked to **update or revise an existing PDF** in Zotero (**default: overwrite/replace cleanly without `v2`/`v3` suffix + keep original creation-date prefix immutable + preserve annotations**):
1. **Check provenance & export annotations first** (`zmind source get [key]` and `zmind --json ann list <key>`, or over SSH on `1001`) to locate native `.tex` + `figures/*.svg` and record all user highlights/boxes/notes to preserve.
2. **Fork / pull native sources**:
   - Local (`1001`): `zmind source fork [key]` copies the original `.tex` + `figures/*.svg` into a fresh work directory.
   - Remote (`1002`/`1003`): pull `absSourceDir` from `1001` via `scp -r "1001:<absSourceDir>" /tmp/print-study-rev-<slug>/` and edit locally before recompiling.
3. **Edit incrementally, keep the original `YYYY-MM-DD ` creation-date prefix untouched, recompile without `v2`/`v3`, visual-QA, import, migrate annotations, and replace**: NEVER change the original `YYYY-MM-DD ` creation date in the filename or Zotero `--title` to today's update date (only note `更新：YYYY-MM-DD` inside `\studymeta` if helpful). Import with `--based-on <oldKey>` + `--source-dir <workDir>` using the **exact original title & creation-date prefix**, recreate all preserved user annotations/highlights in their exact original type, color, and recomputed PDF coordinates, verify via `zmind --json ann list <newKey>`, check and migrate any knowledge-graph edges (`zmind --json graph get <oldKey>` → `zmind graph add` onto `<newKey>`, see `zotero` skill `references/GRAPH.md`), and then remove the old superseded Zotero item (`zmind item delete <oldKey>`).

When creating or revising any PDF that builds on, cites, supports, or contradicts existing Zotero items, also query `zmind --json graph get <key>` for full context before drafting and register the new typed relationships via `zmind graph add <sourceKey> <targetKey> --type <cat> --label "<reason>"` (see `zotero` skill `references/GRAPH.md`).
