#!/usr/bin/env python3
"""Generate the pixel-art header used by the GitHub profile README.

The portrait is the profile's avatar (assets/avatar.png), framed and paired
with a small pixel typeface. Everything else on the profile stays text-first.

Usage:
    python3 scripts/generate_profile_assets.py
"""

from __future__ import annotations

import base64
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"

# Palette sampled from the profile portrait (purple neon, warm skin, cool spark).
BG_TOP = "#090512"
BG_BOTTOM = "#140B27"
FRAME_DARK = "#1B1033"
BORDER = "#2B1A4C"
PURPLE = "#6D28D9"
VIOLET = "#8B5CF6"
LAVENDER = "#A78BFA"
LAVENDER_LIGHT = "#C4B5FD"
WHITE = "#F5F3FF"
MUTED = "#8F80AD"
MUTED_LIGHT = "#B6A7D4"
CYAN = "#4CC9F0"
PINK = "#F15BB5"
GOLD = "#FEE440"

FONT = {
    " ": ("00000",) * 7,
    "A": ("01110", "10001", "10001", "11111", "10001", "10001", "10001"),
    "B": ("11110", "10001", "10001", "11110", "10001", "10001", "11110"),
    "C": ("01111", "10000", "10000", "10000", "10000", "10000", "01111"),
    "D": ("11110", "10001", "10001", "10001", "10001", "10001", "11110"),
    "E": ("11111", "10000", "10000", "11110", "10000", "10000", "11111"),
    "F": ("11111", "10000", "10000", "11110", "10000", "10000", "10000"),
    "G": ("01111", "10000", "10000", "10111", "10001", "10001", "01111"),
    "H": ("10001", "10001", "10001", "11111", "10001", "10001", "10001"),
    "I": ("11111", "00100", "00100", "00100", "00100", "00100", "11111"),
    "J": ("00111", "00010", "00010", "00010", "00010", "10010", "01100"),
    "K": ("10001", "10010", "10100", "11000", "10100", "10010", "10001"),
    "L": ("10000", "10000", "10000", "10000", "10000", "10000", "11111"),
    "M": ("10001", "11011", "10101", "10101", "10001", "10001", "10001"),
    "N": ("10001", "11001", "10101", "10011", "10001", "10001", "10001"),
    "O": ("01110", "10001", "10001", "10001", "10001", "10001", "01110"),
    "P": ("11110", "10001", "10001", "11110", "10000", "10000", "10000"),
    "Q": ("01110", "10001", "10001", "10001", "10101", "10010", "01101"),
    "R": ("11110", "10001", "10001", "11110", "10100", "10010", "10001"),
    "S": ("01111", "10000", "10000", "01110", "00001", "00001", "11110"),
    "T": ("11111", "00100", "00100", "00100", "00100", "00100", "00100"),
    "U": ("10001", "10001", "10001", "10001", "10001", "10001", "01110"),
    "V": ("10001", "10001", "10001", "10001", "10001", "01010", "00100"),
    "W": ("10001", "10001", "10001", "10101", "10101", "10101", "01010"),
    "X": ("10001", "10001", "01010", "00100", "01010", "10001", "10001"),
    "Y": ("10001", "10001", "01010", "00100", "00100", "00100", "00100"),
    "Z": ("11111", "00001", "00010", "00100", "01000", "10000", "11111"),
    "0": ("01110", "10001", "10011", "10101", "11001", "10001", "01110"),
    "1": ("00100", "01100", "00100", "00100", "00100", "00100", "01110"),
    "2": ("01110", "10001", "00001", "00010", "00100", "01000", "11111"),
    "3": ("11111", "00010", "00100", "00010", "00001", "10001", "01110"),
    "4": ("00010", "00110", "01010", "10010", "11111", "00010", "00010"),
    "5": ("11111", "10000", "11110", "00001", "00001", "10001", "01110"),
    "6": ("00110", "01000", "10000", "11110", "10001", "10001", "01110"),
    "7": ("11111", "00001", "00010", "00100", "01000", "01000", "01000"),
    "8": ("01110", "10001", "10001", "01110", "10001", "10001", "01110"),
    "9": ("01110", "10001", "10001", "01111", "00001", "00010", "01100"),
    ",": ("00000", "00000", "00000", "00000", "00110", "00110", "00100"),
    ".": ("00000", "00000", "00000", "00000", "00000", "00110", "00110"),
    "-": ("00000", "00000", "00000", "11111", "00000", "00000", "00000"),
    "&": ("01100", "10010", "10100", "01000", "10101", "10010", "01101"),
    "/": ("00001", "00010", "00010", "00100", "01000", "01000", "10000"),
    "·": ("00000", "00000", "00000", "00100", "00000", "00000", "00000"),
    "?": ("01110", "10001", "00001", "00010", "00100", "00000", "00100"),
}


class Canvas:
    """A tiny painter that keeps rectangle runs in painter order."""

    def __init__(self, width: int, height: int, background: str | None = None):
        self.width = width
        self.height = height
        self.items: list[tuple] = []
        if background:
            self.rect(0, 0, width, height, background)

    def rect(self, x: int, y: int, w: int, h: int, fill: str, opacity: float = 1.0) -> None:
        if w <= 0 or h <= 0:
            return
        self.items.append((int(x), int(y), int(w), int(h), fill, float(opacity)))

    def raw(self, markup: str) -> None:
        self.items.append(("raw", markup))

    def text_width(self, text: str, scale: int, gap: int = 1) -> int:
        text = text.upper()
        return (len(text) * 5 + max(0, len(text) - 1) * gap) * scale

    def text(
        self,
        x: int,
        y: int,
        text: str,
        scale: int,
        color: str,
        *,
        shadow: str | None = None,
        shadow_offset: int = 3,
        gap: int = 1,
    ) -> int:
        text = text.upper()
        width = self.text_width(text, scale, gap)
        if shadow:
            self._pixels(x + shadow_offset, y + shadow_offset, text, scale, shadow, gap)
        self._pixels(x, y, text, scale, color, gap)
        return width

    def _pixels(self, x: int, y: int, text: str, scale: int, color: str, gap: int) -> None:
        cursor = x
        for char in text:
            glyph = FONT.get(char, FONT["?"])
            for gy, row in enumerate(glyph):
                for gx, cell in enumerate(row):
                    if cell == "1":
                        self.rect(cursor + gx * scale, y + gy * scale, scale, scale, color)
            cursor += (5 + gap) * scale

    def svg(self, title: str = "") -> str:
        body: list[str] = []
        buffer: list[tuple[int, int, int, int]] = []
        paint: tuple[str, float] | None = None

        def flush() -> None:
            nonlocal buffer, paint
            if not buffer or paint is None:
                return
            fill, opacity = paint
            path = "".join(f"M{x} {y}h{w}v{h}h-{w}z" for x, y, w, h in buffer)
            opacity_attr = "" if opacity >= 1 else f' fill-opacity="{opacity:g}"'
            body.append(f'<path fill="{fill}"{opacity_attr} d="{path}"/>')
            buffer = []
            paint = None

        for item in self.items:
            if item[0] == "raw":
                flush()
                body.append(item[1])
                continue
            x, y, w, h, fill, opacity = item
            key = (fill, opacity)
            if paint is not None and key != paint:
                flush()
            if paint is None:
                paint = key
            buffer.append((x, y, w, h))
        flush()

        title_tag = f"<title>{title}</title>" if title else ""
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{self.width}" height="{self.height}" '
            f'viewBox="0 0 {self.width} {self.height}" shape-rendering="crispEdges">'
            f"{title_tag}" + "".join(body) + "</svg>\n"
        )


def build_header() -> None:
    width, height = 1200, 300
    canvas = Canvas(width, height, BG_TOP)

    # Vertical wash: five quiet bands instead of a flat black box.
    for index, color in enumerate(["#090512", "#0B0717", "#0E091D", "#110A22", "#140B27"]):
        canvas.rect(0, index * 60, width, 60, color)

    # Pixel stars. Sparse on the left, a little livelier on the right.
    stars = [
        (30, 34, LAVENDER, 0.35, 2), (92, 18, CYAN, 0.30, 1), (180, 26, PINK, 0.25, 1),
        (286, 32, LAVENDER, 0.30, 1), (380, 22, LAVENDER_LIGHT, 0.25, 1),
        (470, 38, CYAN, 0.22, 1), (560, 24, LAVENDER, 0.30, 1), (666, 30, PINK, 0.22, 1),
        (760, 20, LAVENDER_LIGHT, 0.30, 1), (856, 42, LAVENDER, 0.22, 1),
        (980, 58, CYAN, 0.40, 2), (1050, 26, LAVENDER, 0.40, 1),
        (1120, 74, PINK, 0.30, 1), (1160, 40, LAVENDER_LIGHT, 0.35, 1),
        (1010, 148, LAVENDER, 0.30, 1), (1084, 186, CYAN, 0.28, 1),
        (1144, 226, LAVENDER, 0.40, 2), (1040, 252, PINK, 0.30, 1),
        (300, 278, LAVENDER, 0.25, 1), (720, 272, LAVENDER_LIGHT, 0.20, 1),
    ]
    for sx, sy, color, opacity, size in stars:
        canvas.rect(sx, sy, size, size, color, opacity)
        if size == 2:
            canvas.rect(sx - 1, sy + 1, 4, 1, color, opacity * 0.5)
            canvas.rect(sx + 1, sy - 1, 1, 4, color, opacity * 0.5)

    # A soft pixel halo behind the portrait.
    for ring, opacity in [(9, 0.035), (7, 0.045), (5, 0.06)]:
        canvas.rect(56 - ring * 8, 50 - ring * 8, 200 + ring * 16, 200 + ring * 16, PURPLE, opacity)

    # Portrait frame.
    canvas.rect(56, 50, 200, 200, FRAME_DARK)
    canvas.rect(56, 50, 200, 3, BORDER)
    canvas.rect(56, 247, 200, 3, BORDER)
    canvas.rect(56, 50, 3, 200, BORDER)
    canvas.rect(253, 50, 3, 200, BORDER)
    canvas.rect(60, 54, 192, 192, "#0F0A1C")
    canvas.rect(60, 54, 192, 2, PURPLE)
    canvas.rect(60, 244, 192, 2, PURPLE)
    canvas.rect(60, 54, 2, 192, PURPLE)
    canvas.rect(250, 54, 2, 192, PURPLE)

    # Corner brackets on the frame.
    for x, y, w, h in [
        (56, 50, 22, 4), (56, 50, 4, 22),
        (234, 50, 22, 4), (252, 50, 4, 22),
        (56, 246, 22, 4), (56, 228, 4, 22),
        (234, 246, 22, 4), (252, 228, 4, 22),
    ]:
        canvas.rect(x, y, w, h, LAVENDER)

    with open(ASSETS / "avatar.jpg", "rb") as handle:
        avatar_data = base64.b64encode(handle.read()).decode("ascii")
    canvas.raw(
        f'<image x="62" y="56" width="188" height="188" '
        f'href="data:image/jpeg;base64,{avatar_data}" />'
    )

    # Small accent pixels around the portrait.
    canvas.rect(270, 62, 5, 5, CYAN)
    canvas.rect(40, 230, 5, 5, PINK)

    # Name block.
    canvas.rect(316, 74, 9, 9, CYAN)
    canvas.text(334, 68, "SOFTWARE ENGINEER", 3, LAVENDER)

    first = canvas.text(316, 106, "HAMZA", 9, WHITE, shadow="#1A0E33", shadow_offset=4)
    canvas.text(316 + first + 6 * 9, 106, "BALALA", 9, LAVENDER_LIGHT, shadow="#1A0E33", shadow_offset=4)

    # Hairline under the name.
    canvas.rect(316, 190, 640, 2, BORDER)
    canvas.rect(316, 190, 72, 2, PURPLE)
    canvas.rect(396, 190, 12, 2, CYAN)
    canvas.rect(416, 190, 12, 2, PINK)

    # Location and focus.
    canvas.text(316, 210, "MUKALLA, YEMEN", 2, MUTED)
    canvas.rect(492, 218, 5, 5, PURPLE)
    canvas.text(510, 210, "BUILDING RELIABLE WEB PRODUCTS", 2, MUTED_LIGHT)

    # Right-side embers to balance the composition.
    canvas.rect(1000, 82, 6, 6, GOLD, 0.75)
    canvas.rect(1010, 92, 3, 3, GOLD, 0.45)
    canvas.rect(986, 96, 3, 3, GOLD, 0.35)
    canvas.rect(1128, 122, 4, 4, LAVENDER, 0.55)
    canvas.rect(1052, 168, 3, 3, PINK, 0.45)
    canvas.rect(1170, 198, 4, 4, CYAN, 0.40)
    canvas.rect(1090, 246, 3, 3, LAVENDER, 0.40)

    # A restrained frame around the whole header.
    canvas.rect(0, 0, width, 2, BORDER)
    canvas.rect(0, height - 2, width, 2, BORDER)
    canvas.rect(0, 0, 2, height, BORDER)
    canvas.rect(width - 2, 0, 2, height, BORDER)
    for index, color in enumerate([PURPLE, CYAN, PINK]):
        canvas.rect(2 + index * 16, 2, 16, 3, color)
        canvas.rect(width - 2 - (index + 1) * 16, height - 5, 16, 3, color)

    (ASSETS / "header.svg").write_text(
        canvas.svg("Hamza Balala - Software Engineer"),
        encoding="utf-8",
    )
    print("  wrote assets/header.svg")


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    build_header()
