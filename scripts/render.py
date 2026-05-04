"""Render carousel.html into per-slide PNG screenshots.

Usage:
    uv run python scripts/render.py <carousel-dir>

The carousel directory must contain `carousel.html` with one
`<section class="slide">` per slide at the target pixel dimensions.
Output: `<carousel-dir>/images/NN.png` (1-indexed).
"""

from pathlib import Path
import sys

from playwright.sync_api import sync_playwright


def render(carousel_dir: Path) -> list[Path]:
    html = carousel_dir / "carousel.html"
    if not html.exists():
        raise FileNotFoundError(f"missing {html}")

    images_dir = carousel_dir / "images"
    images_dir.mkdir(exist_ok=True)
    for old in images_dir.glob("*.png"):
        old.unlink()

    written: list[Path] = []
    with sync_playwright() as p:
        browser = p.chromium.launch()
        context = browser.new_context(device_scale_factor=2)
        page = context.new_page()
        page.goto(html.absolute().as_uri())
        page.wait_for_load_state("networkidle")

        slides = page.locator(".slide").all()
        if not slides:
            raise RuntimeError("no <section class='slide'> elements found")

        for i, slide in enumerate(slides, start=1):
            out = images_dir / f"{i:02}.png"
            slide.screenshot(path=str(out))
            written.append(out)

        browser.close()

    return written


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__, file=sys.stderr)
        sys.exit(2)

    target = Path(sys.argv[1]).resolve()
    out = render(target)
    for path in out:
        print(path)
