#!/usr/bin/env python3
"""
Build pipeline for print-study-pdf skill (digital-first editorial A4 PDFs):
1. Optional `--check-env` preflight to verify LaTeX engine, SVG renderer, preview tools, and fonts.
2. Convert all SVG figures referenced in (or sibling to) the .tex project into
   crisp vector PDFs via `rsvg-convert -f pdf` (with `cairosvg` fallback).
3. Compile the LaTeX document with `tectonic` (or automatic `xelatex` fallback)
   while injecting templates/ into TEXINPUTS.
4. Copy the final PDF to the requested output path (defaults to ./<stem>.pdf).
5. Optionally render color PNG previews via `pdftoppm` (with macOS PDFKit fallback).
6. Run lightweight PDF quality preflight (page count, A4 geometry, 100% embedded fonts + ToUnicode).
"""

from __future__ import annotations

import argparse
import dataclasses
import json
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent
SKILL_ROOT = SCRIPT_DIR.parent
TEMPLATES_DIR = SKILL_ROOT / "templates"

if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))
import lint_monograph  # noqa: E402


def run(cmd: list[str], env: dict[str, str] | None = None, cwd: Path | None = None) -> None:
    proc = subprocess.run(cmd, env=env, cwd=str(cwd) if cwd else None)
    if proc.returncode != 0:
        sys.exit(proc.returncode)


def _find_tool(name: str) -> str | None:
    found = shutil.which(name)
    if found:
        return found
    # Check common macOS/Linux TeX & Homebrew locations when invoked from minimal shells
    extra_dirs = (
        "/opt/homebrew/bin",
        "/usr/local/bin",
        "/Library/TeX/texbin",
        str(Path.home() / ".cargo" / "bin"),
    )
    for d in extra_dirs:
        candidate = Path(d) / name
        if candidate.is_file() and os.access(candidate, os.X_OK):
            return str(candidate)
    return None


def _install_hint(tool: str) -> str:
    system = platform.system()
    hints = {
        "tectonic": {
            "Darwin": "brew install tectonic",
            "Linux": "cargo install tectonic  # or download binary from https://tectonic-typesetting.github.io/",
            "Windows": "winget install tectonic-typesetting.tectonic  # or scoop install tectonic",
        },
        "librsvg": {
            "Darwin": "brew install librsvg  # or pip install cairosvg",
            "Linux": "sudo apt install librsvg2-bin  # or pip install cairosvg",
            "Windows": "pip install cairosvg",
        },
        "poppler": {
            "Darwin": "brew install poppler",
            "Linux": "sudo apt install poppler-utils",
            "Windows": "winget install oschwartz10612.Poppler  # or scoop install poppler",
        },
    }
    return hints.get(tool, {}).get(system, hints.get(tool, {}).get("Linux", ""))


def check_environment() -> int:
    """Inspect required/optional binaries and system fonts."""
    print(f"[Environment Check] OS={platform.system()} ({platform.machine()})")
    missing_required = False

    def _status(ok: bool, required: bool = False) -> str:
        if ok:
            return "OK"
        return "MISSING (REQUIRED)" if required else "MISSING (optional)"

    # 1. Core LaTeX compiler (tectonic preferred, xelatex supported)
    tectonic = _find_tool("tectonic")
    xelatex = _find_tool("xelatex")
    engine = "tectonic" if tectonic else ("xelatex" if xelatex else "none")
    engine_ok = bool(tectonic or xelatex)
    print(f"  latex engine : {_status(engine_ok, required=True)} ({engine})")
    if not engine_ok:
        missing_required = True
        print(f"    install -> {_install_hint('tectonic')}")

    # 2. SVG -> Vector PDF
    rsvg = _find_tool("rsvg-convert")
    has_cairosvg = False
    try:
        import cairosvg  # type: ignore # noqa: F401

        has_cairosvg = True
    except Exception:
        pass
    svg_ok = bool(rsvg) or has_cairosvg
    svg_impl = "rsvg-convert" if rsvg else ("cairosvg" if has_cairosvg else "none")
    print(f"  svg->pdf     : {_status(svg_ok)} ({svg_impl})")
    if not svg_ok:
        print(f"    install -> {_install_hint('librsvg')}")

    # 3. Preview & PDF inspection tools (poppler preferred; macOS PDFKit fallback for previews)
    poppler_tools = ("pdftoppm", "pdfinfo", "pdffonts")
    poppler_found = [t for t in poppler_tools if _find_tool(t)]
    poppler_ok = len(poppler_found) == len(poppler_tools)
    macos_pdfkit = platform.system() == "Darwin" and bool(_find_tool("swift"))
    if poppler_ok:
        print(f"  preview/qa   : OK ({', '.join(poppler_found)})")
    elif macos_pdfkit:
        print(f"  preview/qa   : OK (macOS PDFKit preview; optional poppler: {', '.join(poppler_found) or 'none'})")
    else:
        print(f"  preview/qa   : {_status(False)} ({', '.join(poppler_found) or 'none'})")
        print(f"    install -> {_install_hint('poppler')}")

    # 4. Font availability probe via fc-list (when available)
    fc_list = _find_tool("fc-list")
    if fc_list:
        res = subprocess.run([fc_list, ":", "family"], capture_output=True, text=True)
        if res.returncode == 0:
            installed = {
                name.strip().lower()
                for line in res.stdout.splitlines()
                for name in line.split(",")
                if name.strip()
            }
            font_slots = [
                ("CJK Serif  ", ["Songti SC", "Noto Serif CJK SC", "Source Han Serif SC", "SimSun"]),
                ("CJK Sans   ", ["PingFang SC", "Hiragino Sans GB", "Noto Sans CJK SC", "Source Han Sans SC", "Microsoft YaHei", "STHeiti"]),
                ("Latin Serif", ["Charter", "Source Serif 4", "Noto Serif", "Georgia", "Liberation Serif"]),
                ("Latin Sans ", ["Helvetica Neue", "Inter", "Noto Sans", "Liberation Sans", "Arial"]),
                ("Monospace  ", ["Maple Mono NF CN", "JetBrains Mono", "Fira Code", "Cascadia Mono", "DejaVu Sans Mono", "Menlo"]),
                ("Math       ", ["STIX Two Math", "Libertinus Math"]),
            ]
            print("[Font Resolution Preview]")
            for slot, candidates in font_slots:
                matched = next((f for f in candidates if f.lower() in installed), None)
                if matched:
                    print(f"  {slot}: {matched}")
                else:
                    print(f"  {slot}: (Tectonic/TeX built-in fallback)")

    return 1 if missing_required else 0


def _render_svg_to_pdf(svg_path: Path, pdf_path: Path, rsvg: str | None) -> None:
    if rsvg:
        run([rsvg, "-f", "pdf", "-o", str(pdf_path), str(svg_path)])
        return
    try:
        import cairosvg  # type: ignore

        cairosvg.svg2pdf(url=str(svg_path), write_to=str(pdf_path))
    except Exception as exc:
        print(
            f"[ERROR] Failed to convert SVG with cairosvg ({exc}). "
            f"Install librsvg or cairosvg: {_install_hint('librsvg')}",
            file=sys.stderr,
        )
        sys.exit(1)


def convert_svgs(source_dir: Path) -> list[Path]:
    """Convert any .svg files in source_dir and source_dir/figures to vector .pdf."""
    search_dirs = [source_dir]
    figures_dir = source_dir / "figures"
    if figures_dir.is_dir():
        search_dirs.append(figures_dir)

    svg_files: list[Path] = []
    for directory in search_dirs:
        svg_files.extend(sorted(directory.glob("*.svg")))

    if not svg_files:
        return []

    rsvg = _find_tool("rsvg-convert")
    if not rsvg:
        try:
            import cairosvg  # type: ignore # noqa: F401
        except Exception:
            print(
                "[ERROR] SVG figures found, but neither rsvg-convert nor cairosvg is available.\n"
                f"  Install via: {_install_hint('librsvg')}",
                file=sys.stderr,
            )
            sys.exit(1)

    converted: list[Path] = []
    for svg_path in svg_files:
        pdf_path = svg_path.with_suffix(".pdf")
        if not pdf_path.exists() or svg_path.stat().st_mtime > pdf_path.stat().st_mtime:
            print(f"[SVG -> Vector PDF] {svg_path.name} -> {pdf_path.name}")
            _render_svg_to_pdf(svg_path, pdf_path, rsvg)
        converted.append(pdf_path)
    return converted


def compile_tex(tex_path: Path, build_dir: Path) -> Path:
    tectonic = _find_tool("tectonic")
    xelatex = _find_tool("xelatex")
    if not tectonic and not xelatex:
        print(
            f"[ERROR] Neither tectonic nor xelatex found. Install via: {_install_hint('tectonic')}",
            file=sys.stderr,
        )
        sys.exit(1)

    build_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    existing_texinputs = env.get("TEXINPUTS", "")
    sep = os.pathsep
    # Trailing separator keeps TeX's default search paths intact
    env["TEXINPUTS"] = f"{tex_path.parent}{sep}{TEMPLATES_DIR}{sep}{existing_texinputs}{sep}"

    if tectonic:
        print(f"[Tectonic] Compiling {tex_path.name} ...")
        run(
            [
                tectonic,
                "-Z",
                f"search-path={TEMPLATES_DIR}",
                "-Z",
                "paper-size=a4",
                "-o",
                str(build_dir),
                str(tex_path),
            ],
            env=env,
            cwd=tex_path.parent,
        )
    else:
        assert xelatex is not None
        print(f"[XeLaTeX] Compiling {tex_path.name} (2 passes for refs & LastPage) ...")
        cmd = [
            xelatex,
            "-interaction=nonstopmode",
            "-halt-on-error",
            f"-output-directory={build_dir}",
            str(tex_path),
        ]
        run(cmd, env=env, cwd=tex_path.parent)
        run(cmd, env=env, cwd=tex_path.parent)

    out_pdf = build_dir / tex_path.with_suffix(".pdf").name
    if not out_pdf.exists():
        print(f"[ERROR] Expected output PDF not found: {out_pdf}", file=sys.stderr)
        sys.exit(1)
    return out_pdf


def _render_preview_macos_pdfkit(pdf_path: Path, preview_dir: Path, dpi: int) -> list[Path]:
    swift = _find_tool("swift")
    if not swift:
        return []
    scale = dpi / 72.0
    swift_code = """
import Foundation
import PDFKit
import AppKit

let args = CommandLine.arguments
let pdfURL = URL(fileURLWithPath: args[1])
let outDir = URL(fileURLWithPath: args[2])
let scale = CGFloat(Double(args[3]) ?? 2.0)

guard let doc = PDFDocument(url: pdfURL) else {
    fputs("[ERROR] PDFKit could not open PDF\\n", stderr)
    exit(1)
}

for i in 0..<doc.pageCount {
    guard let page = doc.page(at: i) else { continue }
    let box = page.bounds(for: .mediaBox)
    let width = Int(ceil(box.width * scale))
    let height = Int(ceil(box.height * scale))
    guard let rep = NSBitmapImageRep(
        bitmapDataPlanes: nil,
        pixelsWide: width,
        pixelsHigh: height,
        bitsPerSample: 8,
        samplesPerPixel: 4,
        hasAlpha: true,
        isPlanar: false,
        colorSpaceName: .calibratedRGB,
        bytesPerRow: 0,
        bitsPerPixel: 0
    ) else { continue }

    NSGraphicsContext.saveGraphicsState()
    if let ctx = NSGraphicsContext(bitmapImageRep: rep) {
        NSGraphicsContext.current = ctx
        let cg = ctx.cgContext
        cg.setFillColor(NSColor.white.cgColor)
        cg.fill(CGRect(x: 0, y: 0, width: width, height: height))
        cg.scaleBy(x: scale, y: scale)
        page.draw(with: .mediaBox, to: cg)
    }
    NSGraphicsContext.restoreGraphicsState()

    if let data = rep.representation(using: .png, properties: [:]) {
        let filename = String(format: "page-%d.png", i + 1)
        try? data.write(to: outDir.appendingPathComponent(filename))
    }
}
"""
    with tempfile.NamedTemporaryFile("w", suffix=".swift", delete=False) as tf:
        tf.write(swift_code)
        script_path = Path(tf.name)
    try:
        print(f"[Preview] Rendering Color PNG pages at {dpi} DPI via macOS PDFKit -> {preview_dir}")
        run([swift, str(script_path), str(pdf_path), str(preview_dir), f"{scale:.4f}"])
    finally:
        script_path.unlink(missing_ok=True)
    return sorted(preview_dir.glob("page-*.png"))


def render_preview(pdf_path: Path, preview_dir: Path, dpi: int = 150) -> list[Path]:
    preview_dir.mkdir(parents=True, exist_ok=True)
    for old in preview_dir.glob("page-*.png"):
        old.unlink()

    pdftoppm = _find_tool("pdftoppm")
    if pdftoppm:
        prefix = preview_dir / "page"
        print(f"[Preview] Rendering Color PNG pages at {dpi} DPI -> {preview_dir}")
        run([pdftoppm, "-png", "-r", str(dpi), str(pdf_path), str(prefix)])
        return sorted(preview_dir.glob("page-*.png"))

    if platform.system() == "Darwin":
        pages = _render_preview_macos_pdfkit(pdf_path, preview_dir, dpi)
        if pages:
            return pages

    print(
        f"[WARN] pdftoppm not found; skipping PNG preview. Install poppler: {_install_hint('poppler')}",
        file=sys.stderr,
    )
    return []


def run_pdf_preflight(pdf_path: Path) -> None:
    """Verify PDF health: exact A4 geometry and 100% embedded fonts with ToUnicode."""
    print("[PDF Preflight]")
    pdfinfo = _find_tool("pdfinfo")
    if pdfinfo:
        res = subprocess.run([pdfinfo, str(pdf_path)], capture_output=True, text=True)
        if res.returncode == 0:
            for line in res.stdout.splitlines():
                if any(line.startswith(k) for k in ("Pages:", "Page size:", "File size:")):
                    print(f"  {line}")
                if line.startswith("Page size:") and "A4" not in line and "595.28 x 841.89" not in line:
                    print("  [WARN] Page size is not standard A4 (595.28 x 841.89 pts)!", file=sys.stderr)
    else:
        size_kb = pdf_path.stat().st_size / 1024.0
        print(f"  File size:       {size_kb:.1f} KB")

    pdffonts = _find_tool("pdffonts")
    if pdffonts:
        res = subprocess.run([pdffonts, str(pdf_path)], capture_output=True, text=True)
        if res.returncode == 0:
            unembedded = []
            missing_uni = []
            for line in res.stdout.splitlines()[2:]:
                cols = line.split()
                if len(cols) >= 6:
                    yn = [c for c in cols if c in ("yes", "no")]
                    if len(yn) >= 3:
                        if yn[0] == "no":
                            unembedded.append(cols[0])
                        if yn[2] == "no":
                            missing_uni.append(cols[0])
            if unembedded:
                print(f"  [WARN] Unembedded fonts detected: {', '.join(unembedded)}", file=sys.stderr)
            if missing_uni:
                print(
                    f"  [WARN] Fonts missing ToUnicode (uni=no): {', '.join(missing_uni)}",
                    file=sys.stderr,
                )
            if not unembedded and not missing_uni:
                print("  Fonts:           100% embedded with ToUnicode (universal viewer safe)")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build modern digital-first editorial A4 PDF.")
    parser.add_argument("tex_file", nargs="?", help="Path to the .tex file to compile")
    parser.add_argument(
        "--check-env",
        action="store_true",
        help="Verify installed toolchain dependencies and font fallback resolution, then exit",
    )
    parser.add_argument(
        "-o",
        "--output",
        help="Destination PDF path (file or directory). Defaults to ./<stem>.pdf",
    )
    parser.add_argument(
        "--preview-dir",
        help="Optional directory to export per-page color PNGs and qa-manifest.json for visual QA",
    )
    parser.add_argument("--dpi", type=int, default=150, help="Preview PNG DPI (default: 150)")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Hard quality gate: abort build before LaTeX compilation if lint_monograph finds any ERROR",
    )
    parser.add_argument(
        "--skip-lint",
        action="store_true",
        help="Skip static source/SVG lint gate (for quick scratch tests only)",
    )
    args = parser.parse_args()

    if args.check_env:
        sys.exit(check_environment())

    if not args.tex_file:
        parser.error("the following arguments are required: tex_file (or pass --check-env)")

    tex_path = Path(args.tex_file).expanduser().resolve()
    if not tex_path.exists():
        print(f"[ERROR] File not found: {tex_path}", file=sys.stderr)
        sys.exit(1)

    if args.output:
        dest = Path(args.output).expanduser().resolve()
        if dest.is_dir() or str(args.output).endswith(("/", "\\")):
            dest.mkdir(parents=True, exist_ok=True)
            dest = dest / tex_path.with_suffix(".pdf").name
        else:
            dest.parent.mkdir(parents=True, exist_ok=True)
    else:
        dest = Path.cwd() / tex_path.with_suffix(".pdf").name

    # Stage 1: Static Quality-Gate Lint (.tex + figures/*.svg + output filename)
    lint_issues: list[lint_monograph.Issue] = []
    if not args.skip_lint:
        lint_issues = lint_monograph.lint_project(tex_path, output_pdf=dest)
        errors = [i for i in lint_issues if i.severity == "ERROR"]
        warns = [i for i in lint_issues if i.severity == "WARN"]
        print(f"[Stage 1 · Quality Gate] {len(errors)} error(s), {len(warns)} warning(s)")
        for issue in lint_issues:
            stream = sys.stderr if issue.severity == "ERROR" else sys.stdout
            print(f"  [{issue.severity}] ({issue.code}) {issue.file}: {issue.message}", file=stream)
        if args.strict and errors:
            print(
                "[BLOCKED] Build stopped by --strict quality gate. Fix all [ERROR] items above and re-run.",
                file=sys.stderr,
            )
            sys.exit(2)

    # Stage 2: Convert SVG figures -> lossless vector PDF
    converted_svgs = convert_svgs(tex_path.parent)

    # Stage 3: Compile LaTeX -> A4 PDF
    with tempfile.TemporaryDirectory(prefix="print-study-build-") as tmp:
        compiled_pdf = compile_tex(tex_path, Path(tmp))
        shutil.copy2(compiled_pdf, dest)
        print(f"[OK] PDF generated: {dest}")

        # Stage 4: Render per-page previews + emit qa-manifest.json for independent Stage 5 QA
        if args.preview_dir:
            pdir = Path(args.preview_dir).expanduser().resolve()
            pages = render_preview(dest, pdir, dpi=args.dpi)
            # Sort naturally (page-1, page-2, ..., page-10)
            pages.sort(key=lambda p: int(p.stem.split("-")[-1]) if p.stem.split("-")[-1].isdigit() else 0)
            for p in pages:
                print(f"  [Preview PNG] {p}")

            manifest_path = pdir / "qa-manifest.json"
            manifest = {
                "pdf": str(dest),
                "tex": str(tex_path),
                "svgs": [str(p.with_suffix(".svg")) for p in converted_svgs],
                "pages": [str(p) for p in pages],
                "page_count": len(pages),
                "lint": {
                    "errors": sum(1 for i in lint_issues if i.severity == "ERROR"),
                    "warnings": sum(1 for i in lint_issues if i.severity == "WARN"),
                    "issues": [dataclasses.asdict(i) for i in lint_issues],
                },
                "stage5_review_checklist": [
                    "Final De-AI Prose Check: zero 3/4-char slogan bullets, zero cheap brain/toolbox metaphors, zero coaching preambles, zero AI cliches.",
                    "Squint/Blur Visualization Test: every figure encodes meaning spatially (proportion, coordinates, topology, walls, alignment, density), NEVER text-in-boxes.",
                    "Zero Redundant SVG Header: no FIG XX eyebrows or subtitle sentences duplicating LaTeX captions below.",
                    "Leadbox & Heading Brevity: leadbox is 2-3 short airy paragraphs (4-6 lines); title/headings are crisp and TOC-scannable.",
                    "Visual Layout Hygiene: zero clipped/overlapping labels, balanced warm-ivory pages (#FAF9F5), clean pagination (no orphan headings or 3-line trailing pages).",
                ],
            }
            manifest_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
            print(f"  [QA Manifest] {manifest_path}")

        run_pdf_preflight(dest)


if __name__ == "__main__":
    main()
