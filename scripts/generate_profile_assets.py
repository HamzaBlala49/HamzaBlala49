#!/usr/bin/env python3
"""Generate the pixel-art header used by the GitHub profile README.

A wide coding desk at sunset: window, laptop, coffee, plants and a tiny
pixel caption underneath. Everything else on the profile stays text-first.

Usage:
    python3 scripts/generate_profile_assets.py
"""

from __future__ import annotations

import random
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
    width, height = 1200, 360
    canvas = Canvas(width, height, "#080411")
    rng = random.Random(12)

    scale = 2

    def s(x: int, y: int, w: int, h: int, color: str, opacity: float = 1.0) -> None:
        canvas.rect(x * scale, y * scale, w * scale, h * scale, color, opacity)

    # ----- room and window -------------------------------------------------
    s(0, 0, 600, 140, "#0A0714")
    s(14, 8, 572, 110, "#0B0716")
    s(14, 8, 572, 2, "#2B1A4C")
    s(14, 8, 2, 110, "#2B1A4C")
    s(584, 8, 2, 110, "#2B1A4C")
    s(20, 14, 560, 98, "#1B1240")

    bands = [
        (14, 28, "#1A1140"), (28, 42, "#271A52"), (42, 54, "#3D2368"),
        (54, 66, "#5E2E7D"), (66, 76, "#8C3B8B"), (76, 84, "#BC4D90"),
        (84, 90, "#E05F8E"), (90, 96, "#FF7D7A"), (96, 100, "#FFA45C"),
        (100, 106, "#FFC766"), (106, 112, "#FFD98E"),
    ]
    for top, bottom, color in bands:
        s(20, top, 560, bottom - top, color)
    for index, (_, bottom, _) in enumerate(bands[:-1]):
        next_color = bands[index + 1][2]
        for x in range(20, 580, 4):
            if (x // 4 + index) % 3 == 0:
                s(x, bottom - 1, 2, 1, next_color, 0.45)

    # Stars.
    for _ in range(36):
        x = rng.randrange(22, 578, 2)
        y = rng.randrange(16, 48, 2)
        color = rng.choice([GOLD, WHITE, PINK, CYAN])
        s(x, y, 1, 1, color, rng.choice([0.35, 0.5, 0.7]))
        if rng.random() < 0.15:
            s(x - 1, y, 1, 1, color, 0.2)

    # Sun with a soft pixel halo.
    sun_x, sun_y, radius = 300, 42, 16
    for cy in range(sun_y - radius - 5, sun_y + radius + 6):
        for cx in range(sun_x - radius - 5, sun_x + radius + 6):
            if not (20 <= cx < 580 and 14 <= cy < 112):
                continue
            distance = ((cx - sun_x) ** 2 + (cy - sun_y) ** 2) ** 0.5
            if radius + 3 <= distance < radius + 5:
                s(cx, cy, 1, 1, "#FF8A5B", 0.08)
            elif radius + 1 <= distance < radius + 3:
                s(cx, cy, 1, 1, "#FFB703", 0.16)
            elif distance < radius:
                color = "#FFE066" if distance < radius - 6 else "#FFC94A"
                s(cx, cy, 1, 1, color)

    # Clouds.
    for cx, cy in [(66, 32), (206, 26), (462, 30), (524, 42)]:
        s(cx, cy, 26, 2, "#FFC1D9", 0.22)
        s(cx + 6, cy - 2, 14, 2, "#FFC1D9", 0.22)
        s(cx - 2, cy + 2, 32, 1, "#FFC1D9", 0.15)

    # Distant mountains.
    for left, top, w in [(20, 92, 46), (74, 86, 32), (118, 94, 46), (182, 88, 34),
                         (232, 94, 38), (286, 90, 30), (332, 94, 46), (392, 88, 34),
                         (438, 94, 36), (488, 88, 34), (526, 94, 48)]:
        for row in range(top, 104, 2):
            inset = int((row - top) * 0.55)
            s(left + inset, row, max(2, w - inset * 2), 2, "#2A1B4E", 0.9)

    # The city.
    back = [
        (22, 64, 24), (48, 52, 18), (68, 60, 26), (96, 48, 20), (118, 58, 22),
        (142, 48, 26), (170, 60, 18), (190, 56, 24), (216, 62, 16), (234, 46, 24),
        (260, 54, 20), (282, 64, 18), (302, 50, 24), (328, 60, 20), (350, 48, 24),
        (376, 58, 18), (396, 50, 24), (422, 62, 18), (442, 54, 22), (466, 64, 16),
        (484, 48, 26), (512, 58, 20), (534, 50, 22), (558, 62, 20),
    ]
    front = [
        (26, 82, 16), (46, 76, 12), (62, 84, 18), (84, 78, 14), (102, 88, 12),
        (118, 80, 16), (138, 86, 12), (154, 78, 18), (176, 90, 12), (192, 82, 16),
        (212, 88, 12), (230, 80, 16), (250, 90, 14), (268, 84, 14), (286, 88, 12),
        (304, 80, 18), (326, 88, 14), (344, 82, 16), (364, 90, 12), (380, 84, 16),
        (400, 90, 14), (418, 82, 16), (438, 88, 12), (454, 80, 18), (476, 90, 14),
        (494, 84, 16), (514, 90, 12), (530, 82, 18), (552, 88, 14), (564, 84, 16),
    ]
    lit = [CYAN, PINK, GOLD, PURPLE, "#7BE0B4"]
    for x, top, w in back:
        s(x, top, w, 104 - top, "#1A1438")
        s(x, top, w, 1, "#241C4A")
        for wx in range(x + 2, x + w - 1, 3):
            for wy in range(top + 3, 102, 4):
                if rng.random() < 0.18:
                    s(wx, wy, 1, 1, rng.choice(lit), 0.30)
    for x, top, w in front:
        s(x, top, w, 104 - top, "#100D24")
        s(x, top, w, 1, "#1A1438")
        for wx in range(x + 2, x + w - 1, 3):
            for wy in range(top + 3, 102, 3):
                if rng.random() < 0.36:
                    s(wx, wy, 1, 1, rng.choice(lit), 0.88)
                elif rng.random() < 0.20:
                    s(wx, wy, 1, 1, "#2A2350")

    # A rooftop antenna and a small neon sign.
    s(245, 32, 2, 14, "#3A2F63")
    s(244, 30, 4, 2, "#FF4D6D")
    s(510, 56, 26, 16, PINK, 0.10)
    s(514, 58, 18, 10, PINK)
    for px, py in [(517, 60), (521, 60), (525, 60), (517, 64), (525, 64), (521, 63)]:
        s(px, py, 2, 1, "#FFE3F2")

    # Window mullions.
    for mx in (190, 410):
        s(mx, 14, 2, 98, "#0B0716")
        s(mx, 14, 1, 98, "#2A1B4E", 0.45)

    # ----- desk ------------------------------------------------------------
    s(0, 104, 600, 8, "#4A3A6E")
    s(0, 104, 600, 1, "#7A67AB")
    s(0, 112, 600, 20, "#241A3E")
    s(0, 132, 600, 4, "#130E24")
    s(0, 136, 600, 4, "#090512")
    s(240, 104, 120, 2, CYAN, 0.06)
    s(350, 104, 80, 2, PINK, 0.05)

    mint = "#06D6A0"
    green = "#7BE0B4"

    # Plant.
    s(62, 94, 28, 12, "#C46A3C")
    s(60, 92, 32, 3, "#E08A55")
    s(64, 94, 24, 1, "#7A3B1E")
    for sx, sy, sh in [(73, 82, 12), (79, 74, 20), (67, 78, 16), (86, 82, 12)]:
        s(sx, sy, 2, sh, "#1F6B4D")
    for lx, ly, lw, lh, color in [
        (58, 86, 5, 3, mint), (64, 78, 5, 4, green), (68, 84, 5, 3, mint),
        (72, 70, 5, 5, mint), (77, 62, 5, 6, green), (82, 70, 5, 5, mint),
        (87, 78, 5, 4, green), (90, 86, 5, 3, mint), (62, 68, 4, 4, green),
        (84, 58, 4, 4, mint), (56, 94, 5, 2, green),
    ]:
        s(lx, ly, lw, lh, color)

    # A few books.
    s(104, 103, 42, 3, "#3A2C6E")
    s(104, 103, 42, 1, "#6B5A96")
    s(108, 100, 34, 3, CYAN)
    s(108, 100, 34, 1, "#A8E8FF")
    s(112, 97, 26, 3, PINK)
    s(112, 97, 26, 1, "#FFD1E3")
    s(146, 101, 2, 2, GOLD)
    s(148, 100, 1, 1, GOLD)

    # Notebook and a small succulent on the right.
    s(420, 103, 46, 3, "#1B1033")
    s(420, 100, 46, 3, PURPLE)
    s(420, 100, 46, 1, LAVENDER)
    s(438, 97, 10, 2, GOLD)
    s(520, 101, 24, 5, "#C46A3C")
    s(518, 99, 28, 2, "#E08A55")
    s(526, 94, 3, 5, "#1F6B4D")
    for lx, ly, lw, lh, color in [(520, 92, 5, 3, green), (526, 90, 5, 4, mint),
                                   (534, 94, 5, 3, green), (530, 96, 4, 2, mint)]:
        s(lx, ly, lw, lh, color)

    # Laptop.
    s(240, 50, 120, 64, CYAN, 0.04)
    s(246, 56, 108, 56, CYAN, 0.04)
    s(260, 62, 80, 44, CYAN)
    s(262, 64, 76, 40, "#08101F")
    s(262, 64, 76, 4, "#101A33")
    s(263, 65, 10, 2, CYAN)
    s(275, 65, 10, 2, PINK)
    s(287, 65, 10, 2, GOLD)
    s(262, 68, 7, 36, "#0B1428")
    for index, y in enumerate(range(71, 102, 3)):
        s(264, y, 1, 1, LAVENDER, 0.35)
        s(267, y, 1, 1, MUTED, 0.30)
    code = [
        (71, [(272, 12, CYAN), (288, 9, PINK), (300, 14, mint)]),
        (74, [(276, 18, GOLD), (297, 10, PURPLE)]),
        (77, [(272, 8, mint), (283, 15, CYAN), (301, 12, PINK)]),
        (80, [(280, 20, PURPLE), (303, 10, GOLD)]),
        (83, [(272, 14, CYAN), (289, 18, PINK)]),
        (86, [(276, 10, GOLD), (289, 20, mint), (312, 8, CYAN)]),
        (89, [(284, 16, PURPLE), (303, 14, GOLD)]),
        (92, [(272, 12, CYAN), (287, 10, PINK), (300, 15, mint)]),
        (95, [(278, 18, GOLD), (299, 12, PURPLE), (314, 8, CYAN)]),
        (98, [(272, 10, mint), (285, 20, CYAN)]),
        (101, [(282, 12, PINK), (297, 14, GOLD)]),
    ]
    for y, segments in code:
        for x, w, color in segments:
            s(x, y, w, 1, color)
    s(330, 98, 2, 4, WHITE)
    s(250, 106, 100, 5, "#4A5178")
    s(250, 106, 100, 1, "#7C86B8")
    for kx in range(260, 331, 4):
        s(kx, 108, 1, 1, "#1B2340")
        s(kx + 1, 110, 1, 1, "#1B2340")
    s(288, 109, 20, 2, "#2A3355")
    s(296, 106, 8, 1, GOLD)

    # Coffee.
    s(352, 105, 38, 2, "#2B2147")
    s(352, 105, 38, 1, "#4A3A6E")
    s(358, 91, 20, 14, PINK)
    s(356, 89, 24, 3, "#FFD1E3")
    s(380, 94, 5, 2, PINK)
    s(384, 96, 1, 5, PINK)
    s(380, 101, 5, 2, PINK)
    for hx, hy in [(363, 94), (365, 94), (367, 94), (363, 95), (364, 95), (365, 95),
                   (366, 95), (367, 95), (364, 96), (365, 96), (366, 96), (365, 97)]:
        s(hx, hy, 1, 1, GOLD)
    for sx, sy, sh, opacity in [(362, 84, 4, 0.40), (366, 79, 5, 0.32),
                                 (371, 83, 3, 0.26), (359, 78, 2, 0.20)]:
        s(sx, sy, 1, sh, "#FFE9F4", opacity)

    # ----- caption ---------------------------------------------------------
    canvas.rect(0, 280, width, 2, "#2B1A4C")
    for index, color in enumerate(["#0A0714", "#0B0718", "#0D081D"]):
        canvas.rect(0, 282 + index * 26, width, 26, color)

    name_gap = 36
    first_w = canvas.text_width("HAMZA", 6)
    second_w = canvas.text_width("BALALA", 6)
    name_x = (width - (first_w + name_gap + second_w)) // 2
    canvas.text(name_x, 292, "HAMZA", 6, WHITE, shadow="#05030A", shadow_offset=3)
    canvas.text(name_x + first_w + name_gap, 292, "BALALA", 6, LAVENDER_LIGHT,
                shadow="#05030A", shadow_offset=3)

    role = "SOFTWARE ENGINEER"
    location = "MUKALLA, YEMEN"
    role_w = canvas.text_width(role, 2)
    location_w = canvas.text_width(location, 2)
    subtitle_width = role_w + 12 + 5 + 12 + location_w
    subtitle_x = (width - subtitle_width) // 2
    canvas.text(subtitle_x, 340, role, 2, LAVENDER)
    canvas.rect(subtitle_x + role_w + 12, 345, 5, 5, PURPLE)
    canvas.text(subtitle_x + role_w + 12 + 5 + 12, 340, location, 2, MUTED)

    # Frame.
    canvas.rect(0, 0, width, 2, "#1B1033")
    canvas.rect(0, height - 2, width, 2, "#1B1033")
    canvas.rect(0, 0, 2, height, "#1B1033")
    canvas.rect(width - 2, 0, 2, height, "#1B1033")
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
