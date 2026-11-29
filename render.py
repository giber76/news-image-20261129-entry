#!/usr/bin/env python3
"""Render the 29 November 2026 world-news front page, 1024x1024 PNG.

Written fresh for news-image-20261129. Layout: masthead, date line,
a lead story, then three columns of short stories, and a footer.
draw() is parameterised by a scale so main() can shrink the item type
until the whole page fits with clear space around every rule.
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
MARGIN = 38
INK = (18, 18, 18)
GREY = (92, 92, 92)
RED = (158, 24, 30)
BLUE = (24, 62, 120)
GREEN = (22, 96, 58)
PAPER = (252, 250, 244)
RULE = (30, 30, 30)
FAINT = (178, 172, 160)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(path, size):
    return ImageFont.truetype(path, max(8, int(round(size))))

def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, lines, x, y, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y

LEAD = {
    "kicker": "LEAD STORY  —  SPAIN",
    "headline": "Spain votes today as the far right stands at the gates of power",
    "deck": ("38.7 million Spaniards choose a new parliament in a snap election. "
             "Polls put the conservative PP first but short of a majority, so Vox — "
             "on course to double its seats — could enter government for the first "
             "time since Franco."),
}

COLUMNS = [
    ("CONFLICT & POWER", RED, [
        ("Taiwan votes as China circles",
         "KMT takes 11 of 22 posts; nuclear vote passes 62%."),
        ("Two tankers hit mines off Hormuz",
         "Blasts near Khasab push Brent crude towards $97."),
        ("Drone debris kills two Italians",
         "Technicians die at a Kuwait military site."),
        ("Funerals for two MSF staff in Gaza",
         "Watchmen killed outside a clinic; 17 MSF staff dead."),
        ("Zelensky: drones sank the Merkury",
         "Kyiv says the strike was not cleared with Europe."),
        ("Houthis claim strikes on Riyadh",
         "Saudi Arabia intercepts missiles; Jizan refinery hit."),
        ("Netanyahu offers rival first turn as PM",
         "A rotating unity government is proposed; talks stall."),
        ("US Air Force cloud platform breached",
         "Hackers got into Cloud One, Reuters reports."),
        ("China drills Taiwan landing tactics",
         "Coastal exercises rehearse an amphibious assault."),
        ("Erdogan signs Mecca defence pact",
         "Turkey approves the deal with Pakistan and Saudi Arabia."),
    ]),
    ("VOTES & POLITICS", BLUE, [
        ("New Zealand ends in deadlock",
         "Luxon's bloc one seat short; a newcomer is kingmaker."),
        ("UK migration lowest since 1997",
         "Net arrivals fall sharply, official figures show."),
        ("Brazilians duped into fighting for Russia",
         "Men lured by high pay ended up on the front line."),
        ("Far-right vigilantes inflame France",
         "Officials blame armed groups for worsening unrest."),
        ("Venezuela's leadership bows to the US",
         "Delcy Rodriguez leads a capitulation after pressure."),
        ("India redraws its electoral map",
         "Delimitation shifts the seats of 97 MPs; DMK backs it."),
        ("Australia charges graduates $1,500 more",
         "International students face a higher fee to stay on."),
        ("AI warning: 2027 'worse than Covid'",
         "A researcher tells families to stock up on food."),
        ("OPEC+ meets today on oil output",
         "Ministers expected to hold targets as prices climb."),
        ("S&P puts Nvidia on downgrade watch",
         "Chip shares wobble after Wall Street's best week."),
    ]),
    ("DISASTER, LIFE & SPORT", GREEN, [
        ("Quake rattles Los Angeles",
         "A 5.0 tremor strikes off California; refinery smoke."),
        ("Eight migrants die off the Canaries",
         "A boat carrying 100 is rescued; six airlifted."),
        ("Eight killed in Peru helicopter crash",
         "A military rescue mission goes down in the valley."),
        ("Macy's parade steps off at last",
         "The 100th parade marches a day late after the storm."),
        ("Markets rally as tech leads",
         "Dow +1.19%, Nasdaq +2.31%; Shanghai jumps 3.7%."),
        ("Spain reach the Davis Cup final",
         "Alcaraz powers a 2-0 win over Britain in Bologna."),
        ("Gukesh and Sindarov draw again",
         "Game four ends level at 2-2 in their title match."),
        ("Pant passes Stokes for sixes",
         "Top six-hitter in Test Championship history."),
        ("Lyon dropped after 13 years",
         "Australia's spin great loses his Test place."),
        ("Black Friday crowds return to stores",
         "182.7 million Americans expected to shop."),
    ]),
]

def draw(scale, pad_extra=0):
    """Draw the whole page at the given item-type scale; return (img, bottom_y)."""
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    x0, x1 = MARGIN, W - MARGIN
    y = 26

    # ---- Masthead ----
    f_mast = font(SERIF_B, 56)
    title = "THE WORLD IN ONE DAY"
    tw = d.textlength(title, font=f_mast)
    d.text(((W - tw) / 2, y), title, font=f_mast, fill=INK)
    y += 68

    f_date = font(SANS_B, 23)
    date = "SUNDAY, 29 NOVEMBER 2026"
    tw = d.textlength(date, font=f_date)
    d.text(((W - tw) / 2, y), date, font=f_date, fill=RED)
    y += 32

    f_sub = font(SERIF, 16)
    sub = "31 stories from every continent — votes, wars, disasters, markets and sport"
    tw = d.textlength(sub, font=f_sub)
    d.text(((W - tw) / 2, y), sub, font=f_sub, fill=GREY)
    y += 26

    d.line([(x0, y), (x1, y)], fill=RULE, width=3)
    y += 6
    d.line([(x0, y), (x1, y)], fill=RULE, width=1)
    y += 14

    # ---- Lead story ----
    f_kick = font(SANS_B, 13)
    d.text((x0, y), LEAD["kicker"], font=f_kick, fill=RED)
    y += 23
    f_head = font(SERIF_B, 36)
    lines = wrap(d, LEAD["headline"], f_head, x1 - x0)
    y = draw_lines(d, lines, x0, y, f_head, INK, 43)
    y += 5
    f_deck = font(SERIF, 16)
    lines = wrap(d, LEAD["deck"], f_deck, x1 - x0)
    y = draw_lines(d, lines, x0, y, f_deck, (52, 52, 52), 22)
    y += 11
    d.line([(x0, y), (x1, y)], fill=RULE, width=2)
    y += 13

    # ---- Three columns ----
    gap = 26
    col_w = (x1 - x0 - 2 * gap) / 3
    f_sec = font(SANS_B, 14)
    f_h = font(SERIF_B, 15 * scale)
    f_d = font(SANS, 12 * scale)
    lead_h = int(round(19 * scale))
    lead_d = int(round(15 * scale))
    pad = max(4, int(round(5 * scale))) + pad_extra
    col_bottoms = []
    for i, (sec, colour, items) in enumerate(COLUMNS):
        cx = x0 + i * (col_w + gap)
        cy = y
        d.text((cx, cy), sec, font=f_sec, fill=colour)
        cy += 21
        d.line([(cx, cy), (cx + col_w, cy)], fill=colour, width=2)
        cy += 11
        for head, deck in items:
            hl = wrap(d, head, f_h, col_w)
            cy = draw_lines(d, hl, cx, cy, f_h, INK, lead_h)
            cy += 2
            dl = wrap(d, deck, f_d, col_w)
            cy = draw_lines(d, dl, cx, cy, f_d, (74, 74, 74), lead_d)
            cy += pad
            d.line([(cx, cy), (cx + col_w, cy)], fill=FAINT, width=1)
            cy += pad
        col_bottoms.append(cy)
    y = max(col_bottoms) + 2

    # ---- Footer ----
    d.line([(x0, y), (x1, y)], fill=RULE, width=2)
    y += 9
    f_foot = font(SANS, 12)
    foot = "Sources: AP · Reuters · wires  —  Sunday 29 November 2026  —  The World in One Day"
    tw = d.textlength(foot, font=f_foot)
    d.text(((W - tw) / 2, y), foot, font=f_foot, fill=GREY)
    y += 22
    return img, y

def main():
    chosen = None
    for scale in (1.0, 0.95, 0.90, 0.85, 0.80, 0.75, 0.70):
        img, bottom = draw(scale)
        if bottom <= H - 6:
            chosen = (scale, img, bottom)
            break
    if chosen is None:
        raise SystemExit("layout still overflows at scale 0.70")
    scale, img, bottom = chosen
    # stretch the column gaps so the footer lands near the bottom edge
    for extra in range(1, 9):
        img2, bottom2 = draw(scale, pad_extra=extra)
        if bottom2 > H - 6:
            break
        img, bottom = img2, bottom2
        if bottom >= 995:
            break
    img.save("entry.png", optimize=True)
    print(f"saved entry.png at scale {scale}, bottom={bottom}")

if __name__ == "__main__":
    main()
