"""Paint the Sunday 29 November 2026 world-news board as a 1024x1024 PNG.

Layout follows the hierarchy the entrant settled on for this daily
bounty: the day's three biggest stories run large across the top,
six medium stories sit under them in two columns, and the rest of
the day fills dense smaller rows below. Every headline below was
checked against reporting dated 29 November 2026 (Reuters, AP,
SCMP, Anadolu, NDTV and regional wires).
"""

from PIL import Image, ImageDraw, ImageFont

CANVAS = 1024
PAPER = (247, 243, 234)
INK = (26, 24, 22)
SOFT = (98, 92, 84)
CARD = (255, 254, 250)
RULE = (203, 196, 182)
BAND = (26, 24, 22)
BAND_TEXT = (247, 243, 234)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

TAG_COLOURS = {
    "AMERICAS": (31, 122, 76),
    "EUROPE": (37, 84, 166),
    "MIDDLE EAST": (178, 44, 36),
    "AFRICA": (183, 102, 26),
    "ASIA": (160, 118, 16),
    "MARKETS": (110, 62, 160),
}

LEAD = [
    ("EUROPE", "Spain swings right; Sanchez concedes",
     "People's Party tops snap vote, needs far-right Vox to govern."),
    ("EUROPE", "Russian drones kill at least 10 in Ukraine",
     "Seven die in Nizhyn; Kyiv says it hit Novoshakhtinsk refinery again."),
    ("MIDDLE EAST", "Netanyahu-Eisenkot unity talks stall",
     "Two-hour meeting ends with no deal on rotating premiership."),
]

SECOND = [
    ("MIDDLE EAST", "Israel clears pilot Gaza stabilisation force",
     "Cabinet backs ISF deployment; 4,000 Palestinians to train in Egypt."),
    ("MIDDLE EAST", "Strike kills two MSF guards at Gaza clinic",
     "MSF blames Israel; Israel says the men were Hamas members."),
    ("MIDDLE EAST", "Pakistan sends troops to Saudi Arabia",
     "Deployment follows Houthi strikes on Jeddah port and gas sites."),
    ("ASIA", "Myanmar airstrikes kill at least 30",
     "Mrauk-U wedding hit kills 21; another strike lands on a market."),
    ("AMERICAS", "US seizes United Fidelity Bank",
     "Biggest US bank failure since 2024; First Citizens takes 22 branches."),
    ("ASIA", "Taiwan votes; PLA jets circle island",
     "KMT holds Taipei, DPP gains; China sends 33 jets and 12 ships."),
]

REST = [
    ("EUROPE", "Switzerland eases arms export rules",
     "Voters narrowly back sales to countries at war."),
    ("EUROPE", "Tirana protesters clash with police",
     "Tear gas and water cannon on Independence Day; dozens hurt."),
    ("EUROPE", "Crete rescues 1,700 migrants",
     "Greek coastguard runs a dozen operations off the island."),
    ("EUROPE", "Kremlin: Europe hinders Ukraine peace",
     "Peskov says Europe refuses direct bilateral talks."),
    ("MIDDLE EAST", "Houthis claim Jeddah port strike",
     "Saudi gas and military targets also hit, group says."),
    ("MIDDLE EAST", "Report: Iran used Starlink vs US forces",
     "SpaceX rejects Washington Post account of two uses."),
    ("MIDDLE EAST", "Israel seeks first Palestinian death penalty",
     "Ben Gvir calls prosecutor's move 'historic'."),
    ("ASIA", "Afghan school blast kills at least 7",
     "Over 90 pupils hurt near Kunar; officials blame mines."),
    ("ASIA", "Kim may visit China in early December",
     "Summit trip reported as ties warm."),
    ("ASIA", "M5.0 quake shakes Okinawa",
     "Tremor off Naha at 13:17; no damage reported."),
    ("AMERICAS", "M5.0 quake rattles Los Angeles",
     "Manhattan Beach tremor spawns 40+ aftershocks."),
    ("AMERICAS", "El Nino floods swamp Peru, Ecuador",
     "Piura waist-deep; 2,000 families hit, 34 dead since August."),
    ("AMERICAS", "Tribunal rejects Argentina Falklands bid",
     "Law-of-sea court votes 18-3 against halting oil project."),
    ("AMERICAS", "Beach Boys co-founder Mike Love dies at 85",
     "Singer behind the band's surf harmonies."),
    ("AFRICA", "Congo Ebola passes 12,052 cases",
     "Deaths reach 5,908; no vaccine for this strain."),
    ("AFRICA", "IMF: South Africa jobless at 32.9%",
     "Growth stuck near 1%, fund warns."),
    ("MARKETS", "Brent near $95.44 on Hormuz risk",
     "US disables 15th ship breaching Iran blockade."),
    ("MARKETS", "US stocks cap best week since 2022",
     "S&P 500 ends at 7,297.49 as Nvidia rebounds."),
]


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    words, lines, current = text.split(), [], ""
    for word in words:
        trial = f"{current} {word}".strip()
        if draw.textlength(trial, font=fnt) <= width or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def tag(draw, x, y, region, size=11):
    fnt = font(SANS_BOLD, size)
    colour = TAG_COLOURS[region]
    draw.rectangle([x, y, x + 3, y + size + 3], fill=colour)
    draw.text((x + 8, y), region, font=fnt, fill=colour)
    return y + size + 8


def card(draw, x, y, w, h, region, headline, blurb, head_size, body_size):
    draw.rectangle([x, y, x + w, y + h], fill=CARD, outline=RULE)
    inner = x + 12
    cursor = tag(draw, inner, y + 10, region)
    head_font = font(SERIF_BOLD, head_size)
    for line in wrap(draw, headline, head_font, w - 24):
        draw.text((inner, cursor), line, font=head_font, fill=INK)
        cursor += head_size + 4
    body_font = font(SANS, body_size)
    for line in wrap(draw, blurb, body_font, w - 24):
        draw.text((inner, cursor), line, font=body_font, fill=SOFT)
        cursor += body_size + 3


def row(draw, x, y, w, region, headline, blurb):
    cursor = tag(draw, x, y, region, size=9)
    head_font = font(SANS_BOLD, 13)
    for line in wrap(draw, headline, head_font, w):
        draw.text((x, cursor), line, font=head_font, fill=INK)
        cursor += 16
    body_font = font(SANS, 11)
    for line in wrap(draw, blurb, body_font, w):
        draw.text((x, cursor), line, font=body_font, fill=SOFT)
        cursor += 13
    return cursor


def main():
    img = Image.new("RGB", (CANVAS, CANVAS), PAPER)
    draw = ImageDraw.Draw(img)

    draw.rectangle([0, 0, CANVAS, 86], fill=BAND)
    draw.text((24, 14), "THE WORLD IN ONE IMAGE", font=font(SERIF_BOLD, 34),
              fill=BAND_TEXT)
    draw.text((24, 54), "Sunday 29 November 2026  -  27 stories, six regions",
              font=font(SANS, 16), fill=(200, 194, 182))

    margin, gap = 20, 12
    col_w = (CANVAS - 2 * margin - 2 * gap) // 3
    y = 100
    for i, (region, headline, blurb) in enumerate(LEAD):
        card(draw, margin + i * (col_w + gap), y, col_w, 140,
             region, headline, blurb, 19, 13)
    y += 152

    half_w = (CANVAS - 2 * margin - gap) // 2
    for i, (region, headline, blurb) in enumerate(SECOND):
        cx = margin + (i % 2) * (half_w + gap)
        cy = y + (i // 2) * 104
        card(draw, cx, cy, half_w, 96, region, headline, blurb, 17, 12)
    y += 3 * 104 + 4

    draw.line([margin, y, CANVAS - margin, y], fill=RULE, width=2)
    y += 12
    col_tops = [y, y, y]
    for i, (region, headline, blurb) in enumerate(REST):
        side = i % 3
        cx = margin + side * (col_w + gap)
        col_tops[side] = row(draw, cx, col_tops[side], col_w,
                             region, headline, blurb) + 6

    footer_y = CANVAS - 30
    draw.line([margin, footer_y - 8, CANVAS - margin, footer_y - 8],
              fill=RULE, width=2)
    draw.text((margin, footer_y),
              "Sources: Reuters, AP, SCMP, Anadolu, NDTV - reporting dated 29 November 2026",
              font=font(SANS, 12), fill=SOFT)

    img.save("entry.png", optimize=True)
    print("entry.png written")


if __name__ == "__main__":
    main()
