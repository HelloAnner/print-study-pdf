#!/usr/bin/env python3
"""
Build pipeline for print-study-pdf skill:
1. Optional `--check-env` preflight to verify external tools and recommended fonts.
2. Convert all SVG figures referenced in (or sibling to) the .tex project into
   crisp vector PDFs via `rsvg-convert -f pdf` (with `cairosvg` fallback).
3. Compile the LaTeX document with `tectonic` while injecting templates/ into TEXINPUTS.
4. Copy the final PDF to the requested output path (defaults to ./<stem>.pdf).
5. Optionally render color and grayscale (B&W print simulation) PNG previews via `pdftoppm`.
6. Run print preflight checks (A4 geometry, 100% embedded fonts + ToUnicode, dark-ink density).
"""

from __future__ import annotations

import argparse
import os
import platform
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES_DIR = SKILL_ROOT / "templates"


def run(cmd: list[str], env: dict[str, str] | None = None, cwd: Path | None = None) -> None:
    proc = subprocess.run(cmd, env=env, cwd=str(cwd) if cwd else None)
    if proc.returncode != 0:
        sys.exit(proc.returncode)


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
        "pillow": {
            "Darwin": "python3 -m pip install pillow",
            "Linux": "python3 -m pip install pillow",
            "Windows": "python -m pip install pillow",
        },
    }
    return hints.get(tool, {}).get(system, hints.get(tool, {}).get("Linux", ""))


def check_environment() -> int:
    """Inspect required/optional binaries, Python modules, and system fonts."""
    print(f"[Environment Check] OS={platform.system()} ({platform.machine()})")
    missing_required = False

    def _status(ok: bool, required: bool = False) -> str:
        if ok:
            return "OK"
        return "MISSING (REQUIRED)" if required else "MISSING (optional)"

    # 1. Core compiler
    tectonic = shutil.which("tectonic")
    print(f"  tectonic     : {_status(bool(tectonic), required=True)}")
    if not tectonic:
        missing_required = True
        print(f"    install -> {_install_hint('tectonic')}")

    # 2. SVG -> Vector PDF (only required when compiling documents with SVG diagrams)
    rsvg = shutil.which("rsvg-convert")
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

    # 3. Poppler utilities (Visual QA & font embedding preflight)
    poppler_tools = ("pdftoppm", "pdfinfo", "pdffonts")
    poppler_found = [t for t in poppler_tools if shutil.which(t)]
    poppler_ok = len(poppler_found) == len(poppler_tools)
    print(f"  poppler      : {_status(poppler_ok)} ({', '.join(poppler_found) or 'none'})")
    if not poppler_ok:
        print(f"    install -> {_install_hint('poppler')}")

    # 4. Pillow (Grayscale ink-density & heavy-dark-block preflight)
    has_pil = False
    try:
        from PIL import Image  # type: ignore # noqa: F401

        has_pil = True
    except Exception:
        pass
    print(f"  pillow       : {_status(has_pil)}")
    if not has_pil:
        print(f"    install -> {_install_hint('pillow')}")

    # 5. Font availability probe via fc-list (when available)
    fc_list = shutil.which("fc-list")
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
                ("Latin Serif", ["Charter", "Source Serif 4", "Noto Serif", "Georgia", "Liberation Serif"]),
                ("Latin Sans ", ["Helvetica Neue", "Inter", "Noto Sans", "Liberation Sans", "Arial"]),
                ("Monospace  ", ["Maple Mono NF CN", "JetBrains Mono", "Fira Code", "Cascadia Mono", "DejaVu Sans Mono", "Menlo"]),
                ("CJK Serif  ", ["Noto Serif CJK SC", "Source Han Serif SC", "Songti SC", "SimSun"]),
                ("CJK Sans   ", ["Noto Sans CJK SC", "Source Han Sans SC", "STHeiti", "Microsoft YaHei", "WenQuanYi Micro Hei"]),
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

    rsvg = shutil.which("rsvg-convert")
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
    tectonic = shutil.which("tectonic")
    if not tectonic:
        print(
            f"[ERROR] tectonic not found. Install via: {_install_hint('tectonic')}",
            file=sys.stderr,
        )
        sys.exit(1)

    build_dir.mkdir(parents=True, exist_ok=True)
    env = os.environ.copy()
    existing_texinputs = env.get("TEXINPUTS", "")
    sep = os.pathsep
    # Trailing separator keeps Tectonic's default search paths intact
    env["TEXINPUTS"] = f"{tex_path.parent}{sep}{TEMPLATES_DIR}{sep}{existing_texinputs}{sep}"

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

    out_pdf = build_dir / tex_path.with_suffix(".pdf").name
    if not out_pdf.exists():
        print(f"[ERROR] Expected output PDF not found: {out_pdf}", file=sys.stderr)
        sys.exit(1)
    return out_pdf


def render_preview(pdf_path: Path, preview_dir: Path, dpi: int = 150, grayscale: bool = False) -> list[Path]:
    pdftoppm = shutil.which("pdftoppm")
    if not pdftoppm:
        print(
            f"[WARN] pdftoppm not found; skipping PNG preview. Install poppler: {_install_hint('poppler')}",
            file=sys.stderr,
        )
        return []

    preview_dir.mkdir(parents=True, exist_ok=True)
    tag = "gray" if grayscale else "page"
    for old in preview_dir.glob(f"{tag}-*.png"):
        old.unlink()

    prefix = preview_dir / tag
    mode_label = "B&W Print Simulation (Grayscale)" if grayscale else "Color"
    print(f"[Preview] Rendering {mode_label} PNG pages at {dpi} DPI -> {preview_dir}")
    cmd = [pdftoppm, "-png", "-r", str(dpi)]
    if grayscale:
        cmd.append("-gray")
    cmd.extend([str(pdf_path), str(prefix)])
    run(cmd)
    return sorted(preview_dir.glob(f"{tag}-*.png"))


def run_print_preflight(pdf_path: Path, gray_pages: list[Path]) -> None:
    """Verify physical print readiness: A4 size, 100% embedded fonts, and ink density."""
    print("[Print Preflight]")
    # 1. Exact A4 page geometry check
    pdfinfo = shutil.which("pdfinfo")
    if pdfinfo:
        res = subprocess.run([pdfinfo, str(pdf_path)], capture_output=True, text=True)
        if res.returncode == 0:
            for line in res.stdout.splitlines():
                if any(line.startswith(k) for k in ("Pages:", "Page size:", "File size:")):
                    print(f"  {line}")
                if line.startswith("Page size:") and "A4" not in line and "595.28 x 841.89" not in line:
                    print("  [WARN] Page size is not standard A4 (595.28 x 841.89 pts)!", file=sys.stderr)

    # 2. 100% embedded fonts & ToUnicode check (safe across printers and web/built-in PDF viewers)
    pdffonts = shutil.which("pdffonts")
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
                print("  Fonts:           100% embedded with ToUnicode (universal viewer & print safe)")

    # 3. Grayscale ink density & heavy-black-block check (if grayscale PNGs rendered)
    if gray_pages:
        try:
            from PIL import Image  # type: ignore

            for gp in gray_pages:
                img = Image.open(gp).convert("L")
                w, h = img.size
                pixels = list(img.getdata())
                total = len(pixels)
                dark_ink = sum(1 for p in pixels if p < 80) / total * 100.0
                mid_tint = sum(1 for p in pixels if 80 <= p < 245) / total * 100.0
                # Check coarse 40x40px blocks (~6.7mm squares at 150 DPI) for concentrated black areas
                block = 40
                heavy_blocks = 0
                for y in range(0, h - block, block):
                    for x in range(0, w - block, block):
                        crop = img.crop((x, y, x + block, y + block))
                        mean_l = sum(crop.getdata()) / (block * block)
                        if mean_l < 65:
                            heavy_blocks += 1
                status = "OK" if heavy_blocks == 0 and dark_ink < 12.0 else "CHECK HEAVY INK"
                print(
                    f"  {gp.name}: dark-ink={dark_ink:.1f}%, light-tint={mid_tint:.1f}%, "
                    f"heavy-dark-blocks={heavy_blocks} [{status}]"
                )
        except ImportError:
            print(f"  [INFO] Pillow not installed; skipping pixel ink-coverage analysis ({_install_hint('pillow')}).")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build A4 print-ready editorial study PDF.")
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
        help="Optional directory to export per-page PNGs for visual QA",
    )
    parser.add_argument(
        "--gray-preview",
        action="store_true",
        help="Also export grayscale PNGs (B&W laser print simulation) into --preview-dir",
    )
    parser.add_argument("--dpi", type=int, default=150, help="Preview PNG DPI (default: 150)")
    args = parser.parse_args()

    if args.check_env:
        sys.exit(check_environment())

    if not args.tex_file:
        parser.error("the following arguments are required: tex_file (or pass --check-env)")

    tex_path = Path(args.tex_file).expanduser().resolve()
    if not tex_path.exists():
        print(f"[ERROR] File not found: {tex_path}", file=sys.stderr)
        sys.exit(1)

    convert_svgs(tex_path.parent)

    with tempfile.TemporaryDirectory(prefix="print-study-build-") as tmp:
        compiled_pdf = compile_tex(tex_path, Path(tmp))

        if args.output:
            dest = Path(args.output).expanduser().resolve()
            if dest.is_dir() or str(args.output).endswith(("/", "\\")):
                dest.mkdir(parents=True, exist_ok=True)
                dest = dest / compiled_pdf.name
            else:
                dest.parent.mkdir(parents=True, exist_ok=True)
        else:
            dest = Path.cwd() / compiled_pdf.name

        shutil.copy2(compiled_pdf, dest)
        print(f"[OK] PDF generated: {dest}")

        gpages: list[Path] = []
        if args.preview_dir:
            pdir = Path(args.preview_dir).expanduser().resolve()
            pages = render_preview(dest, pdir, dpi=args.dpi, grayscale=False)
            for p in pages:
                print(f"  [Preview PNG] {p}")
            if args.gray_preview:
                gpages = render_preview(dest, pdir, dpi=args.dpi, grayscale=True)
                for p in gpages:
                    print(f"  [Grayscale QA] {p}")

        run_print_preflight(dest, gpages)


if __name__ == "__main__":
    main()
