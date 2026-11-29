#!/usr/bin/env python3
"""Render the world-news broadsheet for Saturday 28 November 2026.

Produces a single 1024 by 1024 PNG using only PIL and hand-written text:
eight headline stories in a two-column grid plus an "also today" strip.
"""

from PIL import Image, ImageDraw, ImageFont

PAGE_W = 1024
PAGE_H = 1024
SIDE = 36          # outer margin, left and right
GUTTER = 28        # gap between the two story columns

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SANS_BOLD = FONT_DIR + "/DejaVuSans-Bold.ttf"
SANS = FONT_DIR + "/DejaVuSans.ttf"

COLOUR_PAPER = (248, 246, 240)
COLOUR_NAVY = (20, 38, 74)
COLOUR_RED = (176, 42, 42)
COLOUR_GOLD = (201, 162, 39)
COLOUR_INK = (24, 24, 24)
COLOUR_PALE = (235, 235, 235)

TITLE_FONT = ImageFont.truetype(SANS_BOLD, 46)
DATE_FONT = ImageFont.truetype(SANS_BOLD, 23)
NUMBER_FONT = ImageFont.truetype(SANS_BOLD, 15)
HEADLINE_FONT = ImageFont.truetype(SANS_BOLD, 21)
BODY_FONT = ImageFont.truetype(SANS, 17)
STRIP_TITLE_FONT = ImageFont.truetype(SANS_BOLD, 15)
STRIP_FONT = ImageFont.truetype(SANS, 15)


def text_wrap(canvas, sentence, font, width):
    """Split a sentence into lines no wider than `width` pixels."""
    words = sentence.split()
    lines = []
    current = ""
    for word in words:
        candidate = word if not current else current + " " + word
        if canvas.textlength(candidate, font=font) <= width:
            current = candidate
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


STORIES = [
    {"n": "01", "title": "MACY'S 100TH PARADE MARCHES",
     "text": "The centenary Macy's Thanksgiving Day Parade finally steps off in New York, "
             "8:30am to noon, two days late after a nor'easter forced the first postponement "
             "in its 100-year history. A record 100 balloons and 1,000 clowns march."},
    {"n": "02", "title": "TAIWAN VOTES TO BRING BACK NUCLEAR",
     "text": "Taiwan's referendum to scrap the nuclear-free policy PASSES: 7,434,677 yes "
             "to 4,557,768 no (62%). The KMT wins 11 of 22 local races, the DPP 10; "
             "Chiang Wan-an is re-elected Taipei mayor with 53.7%."},
    {"n": "03", "title": "RECORD DRONE NIGHT OVER RUSSIA",
     "text": "Russia says its defences shot down 1,246 Ukrainian drones overnight, one of "
             "the highest tallies of the war, 460+ aimed at Moscow. Russian strikes still "
             "kill at least 10 civilians across Ukraine, including 7 in Nizhyn."},
    {"n": "04", "title": "BLAST AT AFGHAN SCHOOL KILLS 10",
     "text": "An explosion at a primary and middle school outside Asadabad, Kunar "
             "province, kills 10 and wounds 110, most of them children. Officials blame "
             "negligence at a depot storing mining explosives."},
    {"n": "05", "title": "VICTORIA LANDSLIDE ENDS LABOR RULE",
     "text": "Australia's Liberal-National Coalition sweeps Victoria's state election, "
             "ending 12 years of Labor rule: 48 of 88 lower-house seats called. Labor, "
             "which held 54, falls to as few as 5-7. Jess Wilson, 36, becomes premier."},
    {"n": "06", "title": "SAUDIS DOWN HOUTHI MISSILE AT RIYADH",
     "text": "Saudi air defences intercept a Houthi cruise missile aimed at Riyadh "
             "overnight — the third weapon type fired at the kingdom in 72 hours. The "
             "coalition also downs a ballistic missile aimed at Al-Shuqaiq in Jazan."},
    {"n": "07", "title": "ZELENSKYY ADMITS LIBYA STRIKE UNCOORDINATED",
     "text": "President Zelenskyy admits Ukraine's 22 November naval-drone sinking of the "
             "Russian corvette Merkury off Benghazi was not coordinated with European "
             "partners, after Italy's PM Meloni warned against widening the war."},
    {"n": "08", "title": "MSF OUTRAGED AS TWO STAFF KILLED",
     "text": "Médecins Sans Frontières says an Israeli drone strike killed two of its "
             "staff at its Gaza City clinic on Friday night — 17 MSF staff killed in Gaza "
             "since October 2023. MSF suspends the clinic; the WHO chief calls it outrageous."},
]

ALSO = [
    "Germany passes a record €556bn 2027 budget, incl. ~€140bn defence and €11.6bn Ukraine aid.",
    "Peru confirms 8 dead in a military helicopter crash in the VRAEM coca valley.",
    "Kenya cult leader Paul Mackenzie guilty of 123 more Shakahola deaths.",
    "Spain votes Sunday in a snap general election; final polls put the PP ahead.",
    "Argentina bans its central bank from printing money to fund the government.",
    "Markets end the week with a rally: S&P 500 +1.60%, Nasdaq +2.31%, gold $3,668.50.",
]


def draw_masthead(canvas):
    canvas.rectangle([0, 0, PAGE_W, 118], fill=COLOUR_NAVY)
    canvas.text((PAGE_W // 2, 20), "THE WORLD IN ONE DAY", font=TITLE_FONT,
                fill=(255, 255, 255), anchor="ma")
    canvas.text((PAGE_W // 2, 74), "SATURDAY, 28 NOVEMBER 2026", font=DATE_FONT,
                fill=COLOUR_GOLD, anchor="ma")
    canvas.rectangle([0, 118, PAGE_W, 122], fill=COLOUR_GOLD)


def draw_story(canvas, story, left, top, width):
    """One numbered story cell: red tick, number, headline, wrapped body."""
    canvas.rectangle([left, top, left + 46, top + 3], fill=COLOUR_RED)
    canvas.text((left + 56, top - 2), story["n"], font=NUMBER_FONT, fill=COLOUR_RED)
    cursor = top + 22
    for line in text_wrap(canvas, story["title"], HEADLINE_FONT, width):
        canvas.text((left, cursor), line, font=HEADLINE_FONT, fill=COLOUR_NAVY)
        cursor += 26
    cursor += 6
    for line in text_wrap(canvas, story["text"], BODY_FONT, width):
        canvas.text((left, cursor), line, font=BODY_FONT, fill=COLOUR_INK)
        cursor += 22


def draw_strip(canvas):
    canvas.rectangle([0, 872, PAGE_W, PAGE_H], fill=COLOUR_NAVY)
    canvas.text((SIDE, 884), "ALSO TODAY", font=STRIP_TITLE_FONT, fill=COLOUR_GOLD)
    cursor = 908
    for item in ALSO:
        canvas.rectangle([SIDE, cursor + 5, SIDE + 6, cursor + 11], fill=COLOUR_GOLD)
        canvas.text((SIDE + 16, cursor), item, font=STRIP_FONT, fill=COLOUR_PALE)
        cursor += 19


def main():
    sheet = Image.new("RGB", (PAGE_W, PAGE_H), COLOUR_PAPER)
    canvas = ImageDraw.Draw(sheet)
    draw_masthead(canvas)

    grid_top, grid_bottom = 138, 858
    column_width = (PAGE_W - 2 * SIDE - GUTTER) // 2
    row_height = (grid_bottom - grid_top) // 4
    for position, story in enumerate(STORIES):
        column = position % 2
        row = position // 2
        left = SIDE + column * (column_width + GUTTER)
        top = grid_top + row * row_height
        draw_story(canvas, story, left, top, column_width)

    draw_strip(canvas)
    sheet.save("entry.png", optimize=True)
    print("saved entry.png", sheet.size)


if __name__ == "__main__":
    main()
