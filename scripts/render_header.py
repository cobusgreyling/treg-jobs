#!/usr/bin/env python3
"""Draw assets/header.png. The sentence is the picture. The dollar total stays in the README, where the checker can read it."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets" / "header.png"
BOLD = "/System/Library/Fonts/Supplemental/Arial Bold.ttf"
REGULAR = "/System/Library/Fonts/Supplemental/Arial.ttf"
MONO = "/System/Library/Fonts/Supplemental/Courier New.ttf"

WIDTH = 1280
HEIGHT = 560
PAPER = (246, 241, 231)
INK = (17, 17, 17)
RULE = (17, 17, 17)


def main():
    for path in (BOLD, REGULAR, MONO):
        if not Path(path).is_file():
            raise SystemExit(f"missing font {path}")
    image = Image.new("RGB", (WIDTH, HEIGHT), PAPER)
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, 18, HEIGHT), fill=INK)
    label = ImageFont.truetype(MONO, 28)
    headline = ImageFont.truetype(BOLD, 84)
    second = ImageFont.truetype(REGULAR, 40)
    foot = ImageFont.truetype(MONO, 26)
    x = 88
    draw.text((x, 56), "TREG JOBS", font=label, fill=INK)
    draw.line((x, 108, WIDTH - 72, 108), fill=RULE, width=2)
    draw.text((x, 148), "Stop renting a seat", font=headline, fill=INK)
    draw.text((x, 246), "for one agent run.", font=headline, fill=INK)
    draw.text((x, 360), "Call the job. Keep the receipt.", font=second, fill=INK)
    draw.line((x, 448, WIDTH - 72, 448), fill=RULE, width=2)
    draw.text((x, 480), "github.com/cobusgreyling/treg-jobs", font=foot, fill=INK)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    image.save(OUT, "PNG")
    print(OUT)


if __name__ == "__main__":
    main()
