#!/usr/bin/env python3
"""Generate "The Bright Year" printable journal (A4) and its user guide.

Outputs two print-ready PDFs into the same directory as this script:
  - Bright-Year-Journal-A4.pdf  (cover, undated calendars, to-do lists,
    goal trackers, dot-grid pages)
  - Bright-Year-User-Guide.pdf  (print + tablet/GoodNotes instructions)

Run:  python3 generate_journal.py
"""

import os

from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = A4  # 210 x 297 mm

# ---------------------------------------------------------------- palette
INK = HexColor("#2D3142")
PAPER = HexColor("#FFFDF8")
DOT_GRAY = HexColor("#C8CDD5")
LINE_GRAY = HexColor("#D8DCE2")
SOFT_GRAY = HexColor("#8A90A0")

CORAL = HexColor("#FF6B6B")
ORANGE = HexColor("#FF9F1C")
YELLOW = HexColor("#FFC53D")
TEAL = HexColor("#2EC4B6")
BLUE = HexColor("#3A86FF")
PURPLE = HexColor("#8338EC")
PINK = HexColor("#F15BB5")

RAINBOW = [CORAL, ORANGE, YELLOW, TEAL, BLUE, PURPLE, PINK]

MONTH_COLORS = [BLUE, PINK, TEAL, PURPLE, CORAL, ORANGE,
                YELLOW, TEAL, BLUE, ORANGE, PURPLE, CORAL]
MONTHS = ["JANUARY", "FEBRUARY", "MARCH", "APRIL", "MAY", "JUNE", "JULY",
          "AUGUST", "SEPTEMBER", "OCTOBER", "NOVEMBER", "DECEMBER"]
WEEKDAYS = ["MON", "TUE", "WED", "THU", "FRI", "SAT", "SUN"]

# ---------------------------------------------------------------- fonts
pdfmetrics.registerFont(TTFont(
    "Sans", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont(
    "SansBold", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"))
BOLD, REG = "SansBold", "Sans"


def Y(top_mm):
    """Distance from the top of the page, in mm, to canvas coords."""
    return H - top_mm * mm


def paper_bg(c):
    c.setFillColor(PAPER)
    c.rect(0, 0, W, H, stroke=0, fill=1)


def spaced_text(c, x, y, text, font, size, color, char_space=0,
                align="left"):
    width = c.stringWidth(text, font, size) + char_space * max(
        0, len(text) - 1)
    if align == "center":
        x -= width / 2
    elif align == "right":
        x -= width
    t = c.beginText(x, y)
    t.setFont(font, size)
    t.setFillColor(color)
    t.setCharSpace(char_space)
    t.textOut(text)
    c.drawText(t)
    return width


def rainbow_dots(c, cx, y, r=2.2 * mm, gap=7.5 * mm, colors=RAINBOW):
    total = gap * (len(colors) - 1)
    x = cx - total / 2
    for col in colors:
        c.setFillColor(col)
        c.circle(x, y, r, stroke=0, fill=1)
        x += gap


def rainbow_strip(c, y, h=2.5 * mm):
    seg = W / len(RAINBOW)
    for i, col in enumerate(RAINBOW):
        c.setFillColor(col)
        c.rect(i * seg, y, seg + 0.5, h, stroke=0, fill=1)


def write_line(c, x1, x2, y, color=LINE_GRAY, width=0.6):
    c.setStrokeColor(color)
    c.setLineWidth(width)
    c.line(x1, y, x2, y)


def checkbox(c, x, y, size=4 * mm, color=INK):
    c.setStrokeColor(color)
    c.setLineWidth(1)
    c.roundRect(x, y, size, size, 1 * mm, stroke=1, fill=0)


def footer(c, label, accent):
    c.setFillColor(accent)
    c.circle(W / 2, 8.5 * mm, 1.1 * mm, stroke=0, fill=1)
    spaced_text(c, W / 2, 4.5 * mm, label, REG, 6.5, SOFT_GRAY, 1.2,
                align="center")


# ================================================================ pages
def page_cover(c):
    paper_bg(c)
    rainbow_strip(c, H - 2.5 * mm)
    rainbow_strip(c, 0)
    rainbow_dots(c, W / 2, Y(105))
    spaced_text(c, W / 2, Y(130), "THE BRIGHT YEAR", BOLD, 34, INK, 6,
                align="center")
    write_line(c, W / 2 - 42 * mm, W / 2 + 42 * mm, Y(142), LINE_GRAY, 0.8)
    spaced_text(c, W / 2, Y(152),
                "UNDATED JOURNAL  ·  PLANNER  ·  DOT GRID", REG, 10.5,
                SOFT_GRAY, 2.5, align="center")
    spaced_text(c, W / 2, Y(168), "calendar  ·  to-do lists  ·  goals",
                REG, 9, SOFT_GRAY, 1.5, align="center")
    spaced_text(c, W / 2, Y(272), "KASHVI CRAFT", BOLD, 9, INK, 3.5,
                align="center")
    spaced_text(c, W / 2, Y(279), "A4  ·  PRINT AT HOME  ·  TABLET READY",
                REG, 6.5, SOFT_GRAY, 1.5, align="center")
    c.showPage()


def page_welcome(c):
    paper_bg(c)
    spaced_text(c, 20 * mm, Y(38), "hello!", BOLD, 40, CORAL, 1)
    c.setFont(REG, 10.5)
    c.setFillColor(INK)
    intro = [
        "Welcome to The Bright Year — your undated, start-anytime journal.",
        "Because every page is undated, nothing is ever wasted: begin in",
        "any month, skip weeks guilt-free, and reprint your favourite",
        "pages as many times as you like.",
    ]
    ty = Y(52)
    for ln in intro:
        c.drawString(20 * mm, ty, ln)
        ty -= 6.2 * mm

    spaced_text(c, 20 * mm, Y(92), "THIS JOURNAL BELONGS TO", BOLD, 10,
                TEAL, 2)
    write_line(c, 20 * mm, 130 * mm, Y(102), INK, 0.7)
    spaced_text(c, 20 * mm, Y(116), "STARTING ON", BOLD, 10, PURPLE, 2)
    write_line(c, 20 * mm, 90 * mm, Y(126), INK, 0.7)

    spaced_text(c, 20 * mm, Y(148), "WHAT'S INSIDE", BOLD, 10, ORANGE, 2)
    items = [
        (BLUE, "12 undated monthly calendars — write in your own dates"),
        (CORAL, "6 to-do list pages — top-three priorities + task list"),
        (PURPLE, "Goal pages — a yearly overview and 6 goal trackers"),
        (TEAL, "14 dot-grid pages — notes, sketches, habit trackers"),
    ]
    ty = Y(160)
    for col, txt in items:
        c.setFillColor(col)
        c.circle(22.5 * mm, ty + 1.4 * mm, 1.6 * mm, stroke=0, fill=1)
        c.setFont(REG, 10)
        c.setFillColor(INK)
        c.drawString(28 * mm, ty, txt)
        ty -= 9 * mm

    spaced_text(c, 20 * mm, Y(210), "A LITTLE TIP", BOLD, 10, PINK, 2)
    c.setFont(REG, 10)
    c.setFillColor(INK)
    tip = [
        "Print only what you need this week. The journal is modular —",
        "mix calendar, to-do and dotted pages in any order, and reprint",
        "any page whenever you run out.",
    ]
    ty = Y(220)
    for ln in tip:
        c.drawString(20 * mm, ty, ln)
        ty -= 6.2 * mm
    footer(c, "THE BRIGHT YEAR", CORAL)
    c.showPage()


def page_calendar(c, month, accent):
    paper_bg(c)
    left, right = 14 * mm, W - 14 * mm
    grid_w = right - left

    spaced_text(c, left, Y(30), month, BOLD, 26, accent, 3)
    spaced_text(c, right, Y(30), "20", BOLD, 16, INK, 1, align="right")
    write_line(c, right - 14 * mm, right - 0.5 * mm, Y(30) - 1,
               INK, 0.8)
    c.setFillColor(accent)
    c.rect(left, Y(36), grid_w, 1.2 * mm, stroke=0, fill=1)

    # weekday header
    col_w = grid_w / 7
    head_y = Y(46)
    for i, day in enumerate(WEEKDAYS):
        col = accent if i < 5 else PINK if accent != PINK else ORANGE
        spaced_text(c, left + col_w * (i + 0.5), head_y, day, BOLD, 9,
                    col, 1.5, align="center")

    # 5 rows of undated day cells
    grid_top = 50
    row_h = 32
    c.setLineWidth(0.7)
    for r in range(5):
        for i in range(7):
            x = left + col_w * i
            y = Y(grid_top + row_h * (r + 1))
            c.setStrokeColor(LINE_GRAY)
            c.roundRect(x + 0.8 * mm, y + 0.8 * mm, col_w - 1.6 * mm,
                        row_h * mm - 1.6 * mm, 1.5 * mm, stroke=1, fill=0)
            # date corner
            c.setStrokeColor(accent)
            c.setLineWidth(0.9)
            c.line(x + 3 * mm, Y(grid_top + row_h * r + 8),
                   x + 9 * mm, Y(grid_top + row_h * r + 8))
            c.setLineWidth(0.7)

    # notes strip
    notes_top = grid_top + row_h * 5 + 8
    spaced_text(c, left, Y(notes_top + 4), "NOTES & PRIORITIES", BOLD, 9,
                accent, 2)
    for i in range(3):
        write_line(c, left, right, Y(notes_top + 14 + i * 9))
    footer(c, "MONTHLY CALENDAR", accent)
    c.showPage()


def page_todo(c, accent):
    paper_bg(c)
    left, right = 20 * mm, W - 20 * mm

    spaced_text(c, left, Y(28), "TO-DO LIST", BOLD, 24, accent, 3)
    spaced_text(c, right - 32 * mm, Y(28), "DATE", BOLD, 9, INK, 1.5)
    write_line(c, right - 20 * mm, right, Y(28) - 1, INK, 0.8)
    c.setFillColor(accent)
    c.rect(left, Y(34), right - left, 1.2 * mm, stroke=0, fill=1)

    spaced_text(c, left, Y(46), "TOP 3 PRIORITIES", BOLD, 10, accent, 2)
    box_w = (right - left - 12 * mm) / 3
    for i in range(3):
        x = left + i * (box_w + 6 * mm)
        c.setStrokeColor(accent)
        c.setLineWidth(1.1)
        c.roundRect(x, Y(72), box_w, 20 * mm, 2.5 * mm, stroke=1, fill=0)
        c.setFillColor(accent)
        c.circle(x + 5 * mm, Y(58), 2.6 * mm, stroke=0, fill=1)
        spaced_text(c, x + 5 * mm, Y(59.2), str(i + 1), BOLD, 8,
                    HexColor("#FFFFFF"), 0, align="center")

    spaced_text(c, left, Y(86), "TASKS", BOLD, 10, accent, 2)
    ty = 96
    for i in range(16):
        col = RAINBOW[i % len(RAINBOW)]
        checkbox(c, left, Y(ty + 4.2), color=col)
        write_line(c, left + 8 * mm, right, Y(ty + 4.2))
        ty += 10.2

    spaced_text(c, left, Y(ty + 6), "NOTES", BOLD, 10, accent, 2)
    for i in range(2):
        write_line(c, left, right, Y(ty + 15 + i * 9))
    footer(c, "TO-DO LIST", accent)
    c.showPage()


def page_goals_overview(c):
    paper_bg(c)
    left, right = 20 * mm, W - 20 * mm
    spaced_text(c, left, Y(28), "MY GOALS THIS YEAR", BOLD, 22, PURPLE, 2)
    c.setFillColor(PURPLE)
    c.rect(left, Y(34), right - left, 1.2 * mm, stroke=0, fill=1)
    c.setFont(REG, 9.5)
    c.setFillColor(SOFT_GRAY)
    c.drawString(left, Y(42),
                 "Big-picture first: capture one goal per box, then give "
                 "each its own tracker page.")

    boxes = [(CORAL, "GOAL 1"), (TEAL, "GOAL 2"),
             (ORANGE, "GOAL 3"), (BLUE, "GOAL 4")]
    box_w = (right - left - 8 * mm) / 2
    box_h = 88 * mm
    for i, (col, label) in enumerate(boxes):
        x = left + (i % 2) * (box_w + 8 * mm)
        top = 52 + (i // 2) * 98
        c.setStrokeColor(col)
        c.setLineWidth(1.3)
        c.roundRect(x, Y(top) - box_h, box_w, box_h, 3 * mm, stroke=1,
                    fill=0)
        c.setFillColor(col)
        c.roundRect(x + 5 * mm, Y(top + 4) - 6.4 * mm, 24 * mm, 7 * mm,
                    2 * mm, stroke=0, fill=1)
        spaced_text(c, x + 17 * mm, Y(top + 8.6), label, BOLD, 8,
                    HexColor("#FFFFFF"), 1.5, align="center")
        for j in range(6):
            write_line(c, x + 5 * mm, x + box_w - 5 * mm,
                       Y(top + 24 + j * 10))
    footer(c, "GOALS OVERVIEW", PURPLE)
    c.showPage()


def page_goal_tracker(c, accent):
    paper_bg(c)
    left, right = 20 * mm, W - 20 * mm
    spaced_text(c, left, Y(28), "GOAL TRACKER", BOLD, 22, accent, 2)
    c.setFillColor(accent)
    c.rect(left, Y(34), right - left, 1.2 * mm, stroke=0, fill=1)

    spaced_text(c, left, Y(46), "MY GOAL", BOLD, 10, accent, 2)
    c.setStrokeColor(accent)
    c.setLineWidth(1.2)
    c.roundRect(left, Y(72), right - left, 20 * mm, 2.5 * mm, stroke=1,
                fill=0)

    spaced_text(c, left, Y(84), "WHY IT MATTERS", BOLD, 10, accent, 2)
    for i in range(2):
        write_line(c, left, right, Y(94 + i * 9))

    spaced_text(c, left, Y(116), "DEADLINE", BOLD, 10, accent, 2)
    write_line(c, left + 28 * mm, left + 75 * mm, Y(116) - 1, INK, 0.7)
    spaced_text(c, W / 2 + 5 * mm, Y(116), "REWARD", BOLD, 10, accent, 2)
    write_line(c, W / 2 + 28 * mm, right, Y(116) - 1, INK, 0.7)

    spaced_text(c, left, Y(130), "ACTION STEPS", BOLD, 10, accent, 2)
    ty = 140
    for i in range(7):
        checkbox(c, left, Y(ty + 4.2), color=RAINBOW[i % len(RAINBOW)])
        write_line(c, left + 8 * mm, right, Y(ty + 4.2))
        ty += 11

    spaced_text(c, left, Y(ty + 8), "PROGRESS — COLOUR AS YOU GO", BOLD,
                10, accent, 2)
    seg_w = (right - left - 9 * 2 * mm) / 10
    for i in range(10):
        x = left + i * (seg_w + 2 * mm)
        c.setStrokeColor(RAINBOW[i % len(RAINBOW)])
        c.setLineWidth(1.2)
        c.roundRect(x, Y(ty + 28), seg_w, 9 * mm, 1.5 * mm, stroke=1,
                    fill=0)
        spaced_text(c, x + seg_w / 2, Y(ty + 33), f"{(i + 1) * 10}%",
                    REG, 6.5, SOFT_GRAY, 0, align="center")

    spaced_text(c, left, Y(ty + 44), "NOTES", BOLD, 10, accent, 2)
    for i in range(2):
        write_line(c, left, right, Y(ty + 53 + i * 9))
    footer(c, "GOAL TRACKER", accent)
    c.showPage()


def page_dotted(c, accent):
    paper_bg(c)
    spacing = 5 * mm
    r = 0.35 * mm
    c.setFillColor(DOT_GRAY)
    x = 15 * mm
    while x <= W - 15 * mm + 0.1:
        y = 15 * mm
        while y <= H - 15 * mm + 0.1:
            c.circle(x, y, r, stroke=0, fill=1)
            y += spacing
        x += spacing
    c.setFillColor(accent)
    c.circle(W - 11 * mm, H - 11 * mm, 1.6 * mm, stroke=0, fill=1)
    c.showPage()


def page_thanks(c):
    paper_bg(c)
    rainbow_dots(c, W / 2, Y(120))
    spaced_text(c, W / 2, Y(140), "THANK YOU", BOLD, 24, INK, 5,
                align="center")
    c.setFont(REG, 10)
    c.setFillColor(SOFT_GRAY)
    lines = [
        "Made with love by Kashvi Craft.",
        "This journal is for personal use only — please don't resell or",
        "redistribute the files. Reprint as often as you like!",
    ]
    ty = Y(155)
    for ln in lines:
        c.drawCentredString(W / 2, ty, ln)
        ty -= 6.2 * mm
    rainbow_strip(c, 0)
    c.showPage()


def build_journal(path):
    c = canvas.Canvas(path, pagesize=A4)
    c.setTitle("The Bright Year — Undated Printable Journal (A4)")
    c.setAuthor("Kashvi Craft")
    c.setSubject("Undated journal: calendar, to-do lists, goal trackers, "
                 "dot grid")
    page_cover(c)
    page_welcome(c)
    for month, col in zip(MONTHS, MONTH_COLORS):
        page_calendar(c, month, col)
    for i in range(6):
        page_todo(c, RAINBOW[i % len(RAINBOW)])
    page_goals_overview(c)
    for i in range(6):
        page_goal_tracker(c, RAINBOW[(i + 3) % len(RAINBOW)])
    for i in range(14):
        page_dotted(c, RAINBOW[i % len(RAINBOW)])
    page_thanks(c)
    c.save()


# ================================================================ guide
def guide_header(c, title, accent):
    paper_bg(c)
    rainbow_strip(c, H - 2.5 * mm)
    spaced_text(c, 20 * mm, Y(26), title, BOLD, 20, accent, 2)
    c.setFillColor(accent)
    c.rect(20 * mm, Y(31), W - 40 * mm, 1.1 * mm, stroke=0, fill=1)


def guide_section(c, top, label, accent, lines, bullets=None):
    spaced_text(c, 20 * mm, Y(top), label, BOLD, 11, accent, 1.5)
    ty = Y(top + 9)
    c.setFont(REG, 10)
    c.setFillColor(INK)
    for ln in lines:
        c.drawString(20 * mm, ty, ln)
        ty -= 5.8 * mm
    if bullets:
        for col, txt in bullets:
            c.setFillColor(col)
            c.circle(23 * mm, ty + 1.3 * mm, 1.3 * mm, stroke=0, fill=1)
            c.setFont(REG, 10)
            c.setFillColor(INK)
            c.drawString(28 * mm, ty, txt)
            ty -= 6.4 * mm
    return (Y(0) - ty) / mm  # next "top" position in mm


def build_guide(path):
    c = canvas.Canvas(path, pagesize=A4)
    c.setTitle("The Bright Year — User Guide")
    c.setAuthor("Kashvi Craft")

    # ---- page 1: welcome & contents
    guide_header(c, "USER GUIDE — THE BRIGHT YEAR", CORAL)
    top = guide_section(c, 42, "WELCOME", TEAL, [
        "Thank you for choosing The Bright Year! This guide covers how to",
        "print the journal at home and how to use it digitally on an iPad",
        "or Android tablet. Keep it with the journal PDF — it never",
        "expires, and neither does your journal: every page is undated.",
    ])
    top = guide_section(c, top + 6, "WHAT'S IN THE JOURNAL", PURPLE, [], [
        (CORAL, "Minimalist cover — also the cover shown in GoodNotes"),
        (ORANGE, "Welcome page with a name and start-date line"),
        (BLUE, "12 undated monthly calendars (write in your own dates)"),
        (TEAL, "6 to-do list pages with top-three priority boxes"),
        (PURPLE, "1 yearly goals overview + 6 detailed goal trackers"),
        (PINK, "14 dot-grid pages (5 mm spacing) for notes and sketches"),
        (YELLOW, "Thank-you page with the personal-use licence"),
    ])
    guide_section(c, top + 6, "QUICK START", ORANGE, [
        "1.  Download the journal PDF to your computer, phone or tablet.",
        "2.  Printing? Follow page 2 of this guide.",
        "3.  Using a tablet? Follow page 3.",
        "4.  New to journaling? Page 4 explains every section.",
    ])
    footer(c, "USER GUIDE  ·  PAGE 1 OF 4", CORAL)
    c.showPage()

    # ---- page 2: printing
    guide_header(c, "PRINTING AT HOME", TEAL)
    top = guide_section(c, 42, "PRINTER SETTINGS", BLUE, [
        "Open the PDF in any PDF reader (Adobe Reader, Preview, your",
        "browser) and press Ctrl+P / Cmd+P. Then set:",
    ], [
        (CORAL, "Paper size: A4  ·  Orientation: Portrait"),
        (ORANGE, 'Scale: 100% / "Actual size" — never "Fit to page"'),
        (TEAL, "Colour: ON (the bright palette is the whole point!)"),
        (PURPLE, "Quality: Normal or High"),
    ])
    top = guide_section(c, top + 6, "SINGLE OR DOUBLE-SIDED?", PURPLE, [
        "Both work. For double-sided, choose \"Flip on long edge\" so the",
        "backs are upright. Plain 80 gsm paper is fine; 100-120 gsm feels",
        "more premium and stops felt-tip pens showing through.",
    ])
    top = guide_section(c, top + 6, "PRINT ONLY WHAT YOU NEED", ORANGE, [
        "The journal is modular. In the print dialog, enter a page range",
        "to print extra copies of any section — for example, print the",
        "to-do page twenty times for a month of daily lists.",
    ])
    guide_section(c, top + 6, "BINDING IDEAS", PINK, [], [
        (CORAL, "Hole punch + ring binder — easiest, pages stay swappable"),
        (TEAL, "Fold-back clip or clipboard — zero-cost desk journal"),
        (BLUE, "Spiral binding at a local print/copy shop (very cheap)"),
        (PURPLE, "Staple weekly packs — a light, portable mini journal"),
    ])
    footer(c, "USER GUIDE  ·  PAGE 2 OF 4", TEAL)
    c.showPage()

    # ---- page 3: digital use
    guide_header(c, "USE ON iPAD & ANDROID TABLETS", PURPLE)
    top = guide_section(c, 42, "GOODNOTES (iPAD)", BLUE, [
        "1.  Save the journal PDF to the Files app (or open it from your",
        "     Payhip download email and tap the Share icon).",
        "2.  Choose Share > Open in GoodNotes > Import as a new document.",
        "3.  The minimalist cover becomes your notebook cover.",
        "4.  Write with the pen tool; use the lasso tool to move things.",
    ])
    top = guide_section(c, top + 4, "NOTABILITY, SAMSUNG NOTES, XODO & "
                        "OTHERS", TEAL, [
        "The journal is a standard PDF, so any annotation app works:",
    ], [
        (CORAL, "Notability (iPad): Import > Files > select the PDF"),
        (ORANGE, "Samsung Notes (Android): Menu > Import PDF"),
        (BLUE, "Xodo / Penly / Noteshelf: Open or Import the PDF"),
    ])
    top = guide_section(c, top + 4, "THE UNDATED SUPERPOWER", PINK, [
        "Duplicate any page before writing on it (in GoodNotes: thumbnail",
        "view > tap a page > Copy, then Paste where you need it). One",
        "purchase becomes an endless supply of to-do lists, trackers and",
        "dotted pages.",
    ])
    guide_section(c, top + 4, "TIP: MAKE IT YOURS", ORANGE, [
        "Match your pen colours to the page accents — coral, teal, blue,",
        "purple — or go monochrome for a calmer look. There is no wrong",
        "way to use this journal.",
    ])
    footer(c, "USER GUIDE  ·  PAGE 3 OF 4", PURPLE)
    c.showPage()

    # ---- page 4: how to use each section + licence
    guide_header(c, "HOW TO USE EACH SECTION", ORANGE)
    top = guide_section(c, 42, "MONTHLY CALENDAR", BLUE, [
        "Write the year next to \"20\" and the date on the small coloured",
        "line in each cell — start any month, any year. Weeks run Monday",
        "to Sunday. Use the notes strip for the month's top priorities.",
    ])
    top = guide_section(c, top + 4, "TO-DO LIST", CORAL, [
        "Fill the three priority boxes first — if you finish only those,",
        "the day was a win. Then list everything else below. Tick the",
        "coloured checkboxes as you go.",
    ])
    top = guide_section(c, top + 4, "GOAL TRACKER", PURPLE, [
        "Start on the overview page: one goal per box. Then give each",
        "goal its own tracker — write why it matters, set a deadline and",
        "a reward, break it into action steps, and colour one segment of",
        "the progress bar for every 10% done.",
    ])
    top = guide_section(c, top + 4, "DOT GRID", TEAL, [
        "A 5 mm dot grid for anything: habit trackers, brain dumps, meal",
        "plans, sketches, water trackers, gratitude logs. The tiny corner",
        "dot tells you which way is up.",
    ])
    top = guide_section(c, top + 6, "LICENCE", PINK, [
        "Personal use only. Print or duplicate as many copies as you like",
        "for yourself. Please do not resell, share or redistribute the",
        "files — small shops like ours run on your honesty. Thank you!",
    ])
    guide_section(c, top + 6, "NEED HELP?", YELLOW, [
        "Reply to your Payhip receipt email and we'll get back to you.",
        "Happy journaling!  — Kashvi Craft",
    ])
    footer(c, "USER GUIDE  ·  PAGE 4 OF 4", ORANGE)
    c.showPage()
    c.save()


if __name__ == "__main__":
    journal = os.path.join(HERE, "Bright-Year-Journal-A4.pdf")
    guide = os.path.join(HERE, "Bright-Year-User-Guide.pdf")
    build_journal(journal)
    build_guide(guide)
    for p in (journal, guide):
        print(f"wrote {p} ({os.path.getsize(p) / 1024:.0f} KB)")
