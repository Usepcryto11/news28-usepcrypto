#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news infographic (1024x1024, real text only)."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 36

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

PAPER = (248, 246, 240)
NAVY = (20, 38, 74)
RED = (176, 42, 42)
GOLD = (201, 162, 39)
INK = (24, 24, 24)

f_title = ImageFont.truetype(BOLD, 46)
f_date = ImageFont.truetype(BOLD, 23)
f_kicker = ImageFont.truetype(BOLD, 15)
f_head = ImageFont.truetype(BOLD, 21)
f_body = ImageFont.truetype(REG, 17)
f_foot_head = ImageFont.truetype(BOLD, 15)
f_foot = ImageFont.truetype(REG, 15)


def wrap(draw, text, font, max_w):
    """Greedy word wrap returning a list of lines that fit max_w pixels."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=font) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


STORIES = [
    ("01", "MACY'S 100TH PARADE MARCHES",
     "The centenary Macy's Thanksgiving Day Parade finally steps off in New York, "
     "8:30am to noon, two days late after a nor'easter forced the first postponement "
     "in its 100-year history. A record 100 balloons and 1,000 clowns march."),
    ("02", "TAIWAN VOTES TO BRING BACK NUCLEAR",
     "Taiwan's referendum to scrap the nuclear-free policy PASSES: 7,434,677 yes "
     "to 4,557,768 no (62%). The KMT wins 11 of 22 local races, the DPP 10; "
     "Chiang Wan-an is re-elected Taipei mayor with 53.7%."),
    ("03", "RECORD DRONE NIGHT OVER RUSSIA",
     "Russia says its defences shot down 1,246 Ukrainian drones overnight, one of "
     "the highest tallies of the war, 460+ aimed at Moscow. Russian strikes still "
     "kill at least 10 civilians across Ukraine, including 7 in Nizhyn."),
    ("04", "BLAST AT AFGHAN SCHOOL KILLS 10",
     "An explosion at a primary and middle school outside Asadabad, Kunar "
     "province, kills 10 and wounds 110, most of them children. Officials blame "
     "negligence at a depot storing mining explosives."),
    ("05", "VICTORIA LANDSLIDE ENDS LABOR RULE",
     "Australia's Liberal-National Coalition sweeps Victoria's state election, "
     "ending 12 years of Labor rule: 48 of 88 lower-house seats called. Labor, "
     "which held 54, falls to as few as 5-7. Jess Wilson, 36, becomes premier."),
    ("06", "SAUDIS DOWN HOUTHI MISSILE AT RIYADH",
     "Saudi air defences intercept a Houthi cruise missile aimed at Riyadh "
     "overnight — the third weapon type fired at the kingdom in 72 hours. The "
     "coalition also downs a ballistic missile aimed at Al-Shuqaiq in Jazan."),
    ("07", "ZELENSKYY ADMITS LIBYA STRIKE UNCOORDINATED",
     "President Zelenskyy admits Ukraine's 22 November naval-drone sinking of the "
     "Russian corvette Merkury off Benghazi was not coordinated with European "
     "partners, after Italy's PM Meloni warned against widening the war."),
    ("08", "MSF OUTRAGED AS TWO STAFF KILLED",
     "Médecins Sans Frontières says an Israeli drone strike killed two of its "
     "staff at its Gaza City clinic on Friday night — 17 MSF staff killed in Gaza "
     "since October 2023. MSF suspends the clinic; the WHO chief calls it outrageous."),
]

FOOTER = [
    "Germany passes a record €556bn 2027 budget, incl. ~€140bn defence and €11.6bn Ukraine aid.",
    "Peru confirms 8 dead in a military helicopter crash in the VRAEM coca valley.",
    "Kenya cult leader Paul Mackenzie guilty of 123 more Shakahola deaths.",
    "Spain votes Sunday in a snap general election; final polls put the PP ahead.",
    "Argentina bans its central bank from printing money to fund the government.",
    "Markets end the week with a rally: S&P 500 +1.60%, Nasdaq +2.31%, gold $3,668.50.",
]

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- Masthead ----
d.rectangle([0, 0, W, 118], fill=NAVY)
d.text((W // 2, 20), "THE WORLD IN ONE DAY", font=f_title, fill=(255, 255, 255),
       anchor="ma")
d.text((W // 2, 74), "SATURDAY, 28 NOVEMBER 2026", font=f_date, fill=GOLD, anchor="ma")
d.rectangle([0, 118, W, 122], fill=GOLD)

# ---- Stories: 2 columns x 4 rows ----
top, bottom = 138, 858
col_w = (W - 2 * MARGIN - 28) // 2
row_h = (bottom - top) // 4
for i, (num, head, body) in enumerate(STORIES):
    col = i % 2
    row = i // 2
    x0 = MARGIN + col * (col_w + 28)
    y0 = top + row * row_h
    # red rule + number kicker
    d.rectangle([x0, y0, x0 + 46, y0 + 3], fill=RED)
    d.text((x0 + 56, y0 - 2), num, font=f_kicker, fill=RED)
    # headline
    head_lines = wrap(d, head, f_head, col_w)
    hy = y0 + 22
    for line in head_lines:
        d.text((x0, hy), line, font=f_head, fill=NAVY)
        hy += 26
    # summary
    by = hy + 6
    for line in wrap(d, body, f_body, col_w):
        d.text((x0, by), line, font=f_body, fill=INK)
        by += 22

# ---- Footer strip ----
d.rectangle([0, 872, W, H], fill=NAVY)
d.text((MARGIN, 884), "ALSO TODAY", font=f_foot_head, fill=GOLD)
fy = 908
for item in FOOTER:
    d.rectangle([MARGIN, fy + 5, MARGIN + 6, fy + 11], fill=GOLD)
    d.text((MARGIN + 16, fy), item, font=f_foot, fill=(235, 235, 235))
    fy += 19

img.save("entry.png", optimize=True)
print("saved entry.png", img.size)
