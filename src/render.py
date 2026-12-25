"""Render the mock front pages to PNG in the six Spectra 6 colours.

Needs Google Chrome or Chromium and Pillow. Usage: python3 src/render.py
"""
import shutil
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

SRC = Path(__file__).resolve().parent
OUT = SRC.parent
# Colours used in the HTML: black, white, red, yellow, blue, green
PURE = [(0, 0, 0), (255, 255, 255), (255, 0, 0), (255, 255, 0), (0, 0, 255), (0, 170, 0)]
# Muted approximation of how the panel shows them
PANEL = [(25, 30, 33), (232, 232, 228), (178, 19, 24), (239, 222, 68), (33, 87, 186), (18, 95, 32)]


def flat(colours):
    """Fill a 256-entry palette, padding with the first colour."""
    return [v for c in colours + [colours[0]] * (256 - len(colours)) for v in c]


def main():
    chrome = next((p for n in ("google-chrome", "chromium", "chromium-browser") if (p := shutil.which(n))), None)
    if not chrome:
        raise SystemExit("Google Chrome or Chromium not found")
    palette = Image.new("P", (1, 1))
    palette.putpalette(flat(PURE))
    with tempfile.TemporaryDirectory() as tmp:
        shot = Path(tmp) / "page.png"
        for name in ("daily", "sunday"):
            subprocess.run(
                [chrome, "--headless", "--no-sandbox", "--hide-scrollbars", "--allow-file-access-from-files",
                 "--window-size=1440,2560", f"--screenshot={shot}", (SRC / f"{name}.html").as_uri()],
                check=True, capture_output=True)
            page = Image.open(shot).convert("RGB").quantize(palette=palette, dither=Image.Dither.NONE)
            page.putpalette(flat(PANEL))
            page.convert("RGB").save(OUT / f"{name}.png")


if __name__ == "__main__":
    main()
