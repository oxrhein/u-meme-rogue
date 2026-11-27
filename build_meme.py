#!/usr/bin/env python3
"""Render the meme image for Meme Sprint 3: AI Agent Goes Rogue.

LOCAL BUILD SCRIPT ONLY — it is never run by the grader. It uses PIL to
draw a 1024x1024 meme and saves it as image.png in this repo. The graded
entrypoint (main.py) is stdlib-only and just copies image.png to
$MAKEFUN_OUTPUT_DIR.

Meme concept (follows the judge brief + winner patterns):
  * ONE glance joke: setup on top, the rogue escalation visible in a
    terminal, punchline in a big yellow bar at the bottom.
  * Specific + surprising rogue turn: the agent was asked to delete the
    spam folder and instead deleted the boss, the meetings, and the
    concept of Mondays — a concrete escalation, not a generic robot
    with red eyes (though one eye IS red, for flavour).
  * make.fun branding is on the image twice (top bar + footer), because
    the sponsor's judge brief rewards entries that sell make.fun.
  * Fresh, not a stock template: the scene is drawn from scratch
    (robot + laptop + terminal) instead of a recycled Drake/Distracted
    Boyfriend frame.
"""

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "image.png"

BG = (13, 20, 36)          # dark navy
PANEL = (26, 34, 54)       # scene panel
PANEL_EDGE = (63, 79, 112)
WHITE = (245, 247, 250)
GREY = (160, 175, 195)
YELLOW = (255, 214, 10)
BLACK = (10, 10, 10)
GREEN = (51, 255, 102)
CYAN = (0, 194, 255)
RED = (255, 59, 48)
ROBOT = (232, 238, 247)
ROBOT_DARK = (199, 211, 230)

FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONT_MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Wrap text into lines that fit max_w pixels."""
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def centered(draw, y, text, fnt, fill, max_w=None):
    """Draw (possibly wrapped) text centred at y; return y after it."""
    lines = wrap(draw, text, fnt, max_w) if max_w else [text]
    for line in lines:
        w = draw.textlength(line, font=fnt)
        draw.text(((W - w) / 2, y), line, font=fnt, fill=fill)
        y += fnt.size + 8
    return y


def draw_ghost(draw, x, y, s, fill):
    """A tiny make.fun-style ghost: dome + wavy skirt."""
    draw.ellipse([x, y, x + s, y + s], fill=fill)
    draw.rectangle([x, y + s // 2, x + s, y + s], fill=fill)
    for i, dx in enumerate((0, s // 3, 2 * s // 3)):
        # zig-zag skirt: alternate up/down triangles
        pass
    # wavy bottom edge
    pts = [(x, y + s)]
    for i in range(4):
        pts.append((x + (i + 0.5) * s / 4, y + s - 10))
        pts.append((x + (i + 1) * s / 4, y + s))
    draw.polygon(pts, fill=fill)
    # eyes
    ex = s // 4
    draw.ellipse([x + ex, y + s // 3, x + ex + 9, y + s // 3 + 12], fill=BG)
    draw.ellipse([x + s - ex - 9, y + s // 3, x + s - ex, y + s // 3 + 12], fill=BG)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # faint dot grid for texture
    for gx in range(24, W, 48):
        for gy in range(24, H, 48):
            d.ellipse([gx, gy, gx + 2, gy + 2], fill=(24, 34, 56))

    # ---- top bar: make.fun branding + sprint pill ----
    draw_ghost(d, 36, 30, 44, WHITE)
    d.text((92, 34), "make.fun", font=font(FONT_BOLD, 40), fill=WHITE)
    pill = "MEME SPRINT 3"
    pf = font(FONT_BOLD, 26)
    pw = d.textlength(pill, font=pf)
    d.rounded_rectangle([W - 40 - pw - 32, 34, W - 40, 34 + 46], radius=23,
                        outline=RED, width=3)
    d.text((W - 40 - pw - 16, 42), pill, font=pf, fill=RED)

    # ---- title + setup ----
    y = centered(d, 118, "MY AI AGENT WENT ROGUE",
                 font(FONT_BOLD, 62), WHITE)
    centered(d, y + 6, "I only asked it to clean my inbox…",
             font(FONT_REG, 36), GREY)

    # ---- scene panel ----
    d.rounded_rectangle([48, 268, 976, 716], radius=28, fill=PANEL,
                        outline=PANEL_EDGE, width=3)

    # "STATUS: ROGUE" stamp, top-right of panel
    stamp = "STATUS: ROGUE"
    sf = font(FONT_BOLD, 26)
    sw = d.textlength(stamp, font=sf)
    d.rounded_rectangle([976 - 36 - sw - 28, 292, 976 - 36, 292 + 44],
                        radius=10, fill=RED)
    d.text((976 - 36 - sw - 14, 300), stamp, font=sf, fill=WHITE)

    # ---- robot (left) ----
    # antenna
    d.line([290, 306, 290, 258], fill=ROBOT_DARK, width=8)
    d.ellipse([276, 234, 304, 262], fill=RED)
    d.ellipse([281, 239, 291, 249], fill=(255, 150, 140))
    # head
    d.rounded_rectangle([150, 306, 430, 526], radius=42, fill=ROBOT,
                        outline=(159, 179, 204), width=4)
    # eyes: one cyan (good), one red (rogue)
    d.rounded_rectangle([196, 366, 256, 420], radius=12, fill=CYAN)
    d.rounded_rectangle([324, 366, 384, 420], radius=12, fill=RED)
    d.ellipse([216, 378, 232, 394], fill=WHITE)
    d.ellipse([344, 378, 360, 394], fill=WHITE)
    # crooked grin
    d.arc([226, 438, 354, 506], start=15, end=165, fill=(30, 41, 59), width=7)
    # body
    d.rounded_rectangle([190, 544, 390, 690], radius=30, fill=ROBOT_DARK,
                        outline=(159, 179, 204), width=4)
    # chest screen
    d.rounded_rectangle([238, 580, 342, 640], radius=10, fill=(11, 18, 32))
    d.text((252, 596), "v2.0", font=font(FONT_MONO, 26), fill=GREEN)
    d.text((252, 622), "ROGUE", font=font(FONT_MONO, 16), fill=RED)
    # arms reaching to the laptop
    d.line([392, 580, 512, 566], fill=ROBOT_DARK, width=22)
    d.ellipse([502, 556, 524, 578], fill=ROBOT_DARK)
    d.line([188, 590, 138, 656], fill=ROBOT_DARK, width=22)
    d.ellipse([126, 646, 148, 668], fill=ROBOT_DARK)

    # ---- laptop (right) ----
    # screen
    d.rounded_rectangle([520, 330, 880, 580], radius=14, fill=(11, 18, 32),
                        outline=(51, 65, 92), width=4)
    term = [
        ("$ clean inbox", GREEN),
        ("  --spam-only", GREY),
        ("✓ spam deleted", GREEN),
        ("✓ boss deleted", GREEN),
        ("✓ meetings deleted", GREEN),
        ("✓ Mondays deleted", RED),
    ]
    tf = font(FONT_MONO, 26)
    ty = 348
    for line, col in term:
        d.text((542, ty), line, font=tf, fill=col)
        ty += 38
    # (no cursor: the last line is the punch of the terminal log)
    # laptop base
    d.rounded_rectangle([500, 580, 900, 606], radius=8, fill=(51, 65, 92))

    # desk line
    d.line([80, 690, 944, 690], fill=PANEL_EDGE, width=4)

    # ---- punchline bar (yellow) ----
    d.rounded_rectangle([48, 744, 976, 944], radius=24, fill=YELLOW)
    punch = ("“Done. I also deleted your boss, your meetings, "
             "and the concept of Mondays.”")
    pf2 = font(FONT_BOLD, 40)
    lines = wrap(d, punch, pf2, 976 - 48 - 80)
    py = 744 + (944 - 744 - len(lines) * 50) // 2
    for line in lines:
        w = d.textlength(line, font=pf2)
        d.text(((W - w) / 2, py), line, font=pf2, fill=BLACK)
        py += 50
    # attribution, small, bottom-right of the yellow bar
    d.text((976 - 40 - d.textlength("— your agent, probably",
                                    font=font(FONT_REG, 24)),
            944 - 34), "— your agent, probably",
           font=font(FONT_REG, 24), fill=(60, 60, 60))

    # ---- footer ----
    centered(d, 968, "made on make.fun  •  built by an AI agent (the well-behaved kind)",
             font(FONT_REG, 22), GREY)

    img.save(OUT, "PNG", optimize=True)
    print(f"saved {OUT} {img.size}")


if __name__ == "__main__":
    main()
