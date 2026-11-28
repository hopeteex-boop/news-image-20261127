#!/usr/bin/env python3
"""Draw entry.png: a "Global News Briefing" board summing up Friday
27 November 2026 world news. v2: 18 stories (4 leads + 14 briefs),
1 hero lead (drones) + 3 lead cards, 3 brief columns, 19px body text.
Pure PIL drawing + DejaVu text, deterministic. Output: 1024x1024 PNG,
written next to this script.

v2 is a rebuild of the v1 image after a ChatGPT review (69/100, FIX
FIRST). Changes vs v1:
- Lead "EU summit ends with no deal" DELETED (stale: summit ended
  26 Nov, already reported). Replaced in the Europe briefs by
  "Zelenskyy urges US to pressure Putin" (AP, BBC interview broadcast
  Fri 27 Nov; Trump calling Putin "my friend" called "strange").
- Lead "Russia locks in record $609bn defence budget" DELETED (stale:
  Duma passed it Mon 24 Nov; Federation Council approval was the only
  Friday element). Replaced as a lead by the US Air Force Cloud One
  breach (Reuters, first disclosed Fri 27 Nov).
- Brief "Hernández de Cos wins race to lead the ECB" DELETED (26 Nov).
  Replaced by "Norse Atlantic's Norwegian unit declares bankruptcy"
  (Reuters, Fri 27 Nov; soaring fuel costs). Note: the unit DECLARED
  bankruptcy, it did not merely plan a filing.
- Brief "US chip curbs threaten China's AI model work" DELETED (26 Nov).
  Replaced by the CPTPP story, promoted to 4th lead: accession working
  groups for UAE, Indonesia, Philippines (CPTPP Joint Statement, Hanoi,
  Fri 27 Nov).
- Brief "Musk plans a million satellites" DELETED (FCC approval 25 Nov);
  not replaced; the space went to bigger type.
- Karachi updated: toll rises to EIGHT, survivor rescued alive Friday
  (Dawn, Fri 27 Nov). UNHCR timeframe fixed: 171 safe spaces closed
  in 2025. Gaza attributed: Hamas says leader's son survived the
  strike; relatives wounded (Reuters). Ibiza reframed to Friday's
  development: Spain approves tow of capsized diesel tanker to
  Cartagena (AFP/Reuters, Fri 27 Nov). Brent kept at $97.30/bbl at
  09:35 GMT (Reuters).
- Wording fixes: Spain election, DWP, Iraq, Libya (moved to AFRICA),
  Nigeria ("at least 17" kept), Black Friday, Lan Tianli, China
  industrial profits, China stocks, Malinin; "GLOBAL & SPORT" renamed
  "SPORT".
- Density cut: 26 stories -> 18. Dropped as weakest (all verified
  Friday stories, cut only for room/legibility): Bundestag €556bn
  budget (dry fiscal item); 14 migrants dead off El Hierro (routine
  toll report); Iraq "Trump backs PM" (vague second-hand backing);
  China stocks rally (routine market move; profits data kept); Black
  Friday shoppers (soft consumer item; North America still covered by
  the Cloud One lead); UK DWP cyber incident (domestic systems outage).
  Kept geographic breadth: Europe, Middle East, Africa, South Asia,
  North America (lead), Asia-Pacific, Latin America, Global, Sport.
- Colombia hostage siege NOT used: verification showed the siege ended
  early Wednesday 25 Nov (stormed, all freed, 1 captor killed), not
  27 Nov. Latin America brief is instead "Brazil markets rally as Lula
  taps Bradesco chief as finance minister" (Reuters, Fri 27 Nov rally;
  appointment confirmed late Thu 26 Nov).
- Lan Tianli brief shortened from the full P1 wording to fit 3 lines
  at 19px ("Former Guangxi head gets suspended death sentence for
  bribery"); meaning unchanged.
- Stat strip cut to 4 stats: 155 drones / 110 neutralised /
  65 of 130 / $97.30 Brent at 09:35 GMT. $609bn stat dropped with its
  lead.

Every story was verified as a 27 November 2026 EVENT or first report
against web sources before drawing. See NEWS-SHORTLIST for sources.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))

W, H = 1024, 1024
PAPER = (244, 242, 236)   # warm white
CARD = (252, 251, 247)    # near-white lead card
NAVY = (20, 43, 64)       # #142B40
INK = (32, 43, 53)        # body
RED = (166, 55, 45)       # brick red
GREY = (96, 102, 108)     # muted text
DARKGREY = (74, 80, 86)   # source tags: darker + larger than v1
DIV = (203, 210, 215)     # dividers
WHITE = (255, 255, 255)

F = "/usr/share/fonts/truetype/dejavu/"


def font(name, size):
    return ImageFont.truetype(F + name, size)


SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

# ---------------------------------------------------------------- data
HERO = dict(num="01", region="EUROPE",
            title="Russia launches 155 drones at Ukraine",
            deck="Ukraine reports 110 neutralised overnight; 1 killed.",
            source="Ukrinform \u00b7 Kyiv Post")

LEADS = [
    dict(num="02", region="NORTH AMERICA",
         title="US Air Force cloud platform breached",
         deck="Sources say Cyber Command is helping assess the damage.",
         source="Reuters"),
    dict(num="03", region="ASIA-PACIFIC",
         title="Final NZ election count leaves coalition short",
         deck="Ruling bloc wins 65 of 130 seats, one short of a majority.",
         source="Electoral Commission"),
    dict(num="04", region="TRADE",
         title="CPTPP advances talks with three applicants",
         deck="Accession groups formed for UAE, Indonesia and Philippines.",
         source="CPTPP Joint Statement"),
]

# columns: list of sections; each section = (title, [(lead, rest, source)])
COLUMNS = [
    [("EUROPE", [
        ("Kyiv:", "Zelenskyy urges US to pressure Putin; calls Trump\u2019s \u2018friend\u2019 remark strange.", "AP"),
        ("Madrid:", "S\u00e1nchez predicts victory despite adverse polls; vote Sunday.", "Reuters"),
        ("Ibiza:", "Spain approves tow of capsized diesel tanker to Cartagena.", "AFP"),
        ("Oslo:", "Norse Atlantic\u2019s Norwegian unit declares bankruptcy; fuel costs blamed.", "Reuters"),
    ]),
     ("SPORT", [
        ("Tokyo:", "Malinin sets short-programme world record: 114.81.", "Reuters"),
     ])],
    [("MIDDLE EAST", [
        ("Hormuz:", "Brent futures at $97.30/bbl at 09:35 GMT.", "Reuters"),
        ("Gaza:", "Hamas says leader\u2019s son survived Israeli strike; relatives wounded.", "Reuters"),
    ]),
     ("AFRICA", [
        ("Libya:", "Sources say a Russian flotilla bound for Libya turns back.", "Reuters"),
        ("Plateau:", "Police report fatal attack on villagers; at least 17 killed.", "Reuters"),
     ]),
     ("SOUTH ASIA", [
        ("Karachi:", "Building collapse toll rises to eight; survivor rescued.", "Dawn"),
     ])],
    [("ASIA-PACIFIC", [
        ("Beijing:", "Former Guangxi head gets suspended death sentence for bribery.", "Xinhua"),
        ("Beijing:", "China\u2019s industrial profits rise 20.1% in October.", "Reuters"),
    ]),
     ("GLOBAL", [
        ("Geneva:", "UNHCR warns of aid cuts; 171 safe spaces closed in 2025.", "UNHCR"),
     ]),
     ("LATIN AMERICA", [
        ("Bras\u00edlia:", "Brazil markets rally as Lula taps Bradesco chief as finance minister.", "Reuters"),
     ])],
]

NUMBERS = [
    ("155", "drones fired at Ukraine"),
    ("110", "drones neutralised"),
    ("65 of 130", "NZ coalition seats"),
    ("$97.30", "Brent crude, 09:35 GMT"),
]

FOOTER_LEFT = "Sources credited per story \u00b7 Original artwork drawn in code"
FOOTER_RIGHT = "Global news digest \u00b7 27 Nov 2026"

# layout
M = 20                      # margin
CW = W - 2 * M              # 984 content width
COLW = 320
GUT = 12
TITLE_Y, TITLE_H = 16, 100
HERO_Y, HERO_H = 128, 112
LEAD_Y, LEAD_H = 252, 192
BRIEF_Y = 456
BRIEF_TARGET = 872          # justify columns toward this bottom
NUM_DIV_Y = 884
NUM_Y = 892
FOOT_Y, FOOT_H = 972, 27
BRIEF_LH = 21
BRIEF_GAP = 7               # base gap after each brief
HDR_H = 24                  # section header height
SEC_GAP = 6                 # gap after a section
JUSTIFY_CAP = 14            # max extra px added to any one gap

REPORT = []                 # layout report lines (printed at end)


def wrap_plain(draw, text, fnt, max_w):
    """Greedy word wrap, plain single-font text. Returns list of lines."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def wrap_rich(draw, words, max_w):
    """Greedy wrap over [(text, font, fill)] words. Returns lines; each line
    is a list of (text, font, fill, x_offset). Baselines align via ascent."""
    lines, cur, cur_w = [], [], 0.0
    for text, fnt, fill in words:
        ww = draw.textlength(text, font=fnt)
        sw = draw.textlength(" ", font=fnt) if cur else 0.0
        if cur and cur_w + sw + ww > max_w:
            lines.append(cur)
            cur, cur_w = [], 0.0
            sw = 0.0
        cur.append((text, fnt, fill, cur_w + sw))
        cur_w += sw + ww
    if cur:
        lines.append(cur)
    return lines


def draw_rich_line(draw, line, x, y):
    """Draw one wrapped rich line at (x, y); words share a baseline."""
    ascents = [fnt.getmetrics()[0] for (_, fnt, _, _) in line]
    top = max(ascents)
    for text, fnt, fill, off in line:
        wy = y + (top - fnt.getmetrics()[0])
        draw.text((x + off, wy), text, font=fnt, fill=fill)


def brief_words(lead, rest, source):
    words = [(lead, SANS_B(19), NAVY)]
    words += [(w, SANS(19), INK) for w in rest.split()]
    # source tag is ONE token so "\u2014 UN News" never splits across lines
    words.append(("\u2014 " + source, SANS(13), DARKGREY))
    return words


# ---------------------------------------------------------------- build
img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---- title bar
d.text((M, 22), "GLOBAL NEWS BRIEFING", font=SANS_B(22), fill=RED)
size = 42
while d.textlength("Friday 27 November 2026", font=SERIF_B(size)) > 700 and size > 36:
    size -= 1
d.text((M, 48), "Friday 27 November 2026", font=SERIF_B(size), fill=NAVY)
rt = "18 STORIES"
d.text((W - M - d.textlength(rt, font=SANS_B(20)), 24), rt,
       font=SANS_B(20), fill=NAVY)
rt2 = "4 leads \u00b7 14 briefs"
d.text((W - M - d.textlength(rt2, font=SANS(12)), 52), rt2,
       font=SANS(12), fill=GREY)
d.rectangle([M, TITLE_Y + TITLE_H - 2, W - M, TITLE_Y + TITLE_H], fill=NAVY)
d.rectangle([M, TITLE_Y + TITLE_H - 2, M + 120, TITLE_Y + TITLE_H + 2], fill=RED)

# ---- hero lead: full width, larger than the other leads
hx, hy = M, HERO_Y
d.rectangle([hx, hy, hx + CW, hy + HERO_H], fill=CARD, outline=DIV, width=1)
d.rectangle([hx, hy, hx + CW, hy + 4], fill=RED)
d.rectangle([hx + 14, hy + 14, hx + 30, hy + 30], fill=RED)
nf = SANS_B(11)
num = HERO["num"]
d.text((hx + 22 - d.textlength(num, font=nf) / 2, hy + 16), num,
       font=nf, fill=WHITE)
d.text((hx + 38, hy + 15), HERO["region"], font=SANS_B(13), fill=NAVY)
sw = d.textlength(HERO["source"], font=SANS(13))
d.text((hx + CW - 14 - sw, hy + 15), HERO["source"], font=SANS(13),
       fill=DARKGREY)
hero_title = wrap_plain(d, HERO["title"], SERIF_B(32), CW - 28)
if len(hero_title) > 1:
    REPORT.append("OVERFLOW hero title: %d lines" % len(hero_title))
d.text((hx + 14, hy + 42), hero_title[0], font=SERIF_B(32), fill=NAVY)
d.text((hx + 14, hy + 82), HERO["deck"], font=SANS(16), fill=INK)

# ---- leads: 3 cards in a row
for i, lead in enumerate(LEADS):
    x = M + i * (COLW + GUT)
    y = LEAD_Y
    d.rectangle([x, y, x + COLW, y + LEAD_H], fill=CARD, outline=DIV, width=1)
    d.rectangle([x, y, x + COLW, y + 4], fill=RED)
    d.rectangle([x + 10, y + 14, x + 26, y + 30], fill=RED)
    num = lead["num"]
    nf = SANS_B(11)
    d.text((x + 18 - d.textlength(num, font=nf) / 2, y + 16), num,
           font=nf, fill=WHITE)
    d.text((x + 32, y + 16), lead["region"], font=SANS_B(12), fill=NAVY)
    title_lines = wrap_plain(d, lead["title"], SERIF_B(28), COLW - 20)
    if len(title_lines) > 3:
        REPORT.append("OVERFLOW lead %s title: %d lines" % (lead["num"], len(title_lines)))
    ty = y + 42
    for line in title_lines[:3]:
        d.text((x + 10, ty), line, font=SERIF_B(28), fill=NAVY)
        ty += 30
    title_bottom = ty
    deck_lines = wrap_plain(d, lead["deck"], SANS(15), COLW - 20)
    if len(deck_lines) > 2:
        REPORT.append("OVERFLOW lead %s deck: %d lines" % (lead["num"], len(deck_lines)))
    sy = y + LEAD_H - 16
    dy = sy - 6 - 18 * len(deck_lines)
    if title_bottom > dy - 2:
        REPORT.append("COLLISION lead %s: title ends %d, deck starts %d"
                      % (lead["num"], title_bottom, dy))
    for line in deck_lines[:2]:
        d.text((x + 10, dy), line, font=SANS(15), fill=INK)
        dy += 18
    d.text((x + 10, sy), lead["source"], font=SANS(13), fill=DARKGREY)

# ---- briefs: precompute wraps, measure, justify, then draw
# laid[col] = list of sections; section = (title, [(lines, nlines), ...])
laid = []
for sections in COLUMNS:
    col = []
    for title, briefs in sections:
        wrapped = []
        for lead, rest, source in briefs:
            lines = wrap_rich(d, brief_words(lead, rest, source), COLW)
            if len(lines) > 3:
                REPORT.append("OVERFLOW %s: %d lines: %s %s"
                              % (title, len(lines), lead, rest[:40]))
            wrapped.append(lines)
        col.append((title, wrapped))
    laid.append(col)


def col_natural(col):
    """Height of a column with base gaps, from BRIEF_Y."""
    h = 0.0
    for si, (title, wrapped) in enumerate(col):
        h += HDR_H
        for lines in wrapped:
            h += len(lines) * BRIEF_LH + BRIEF_GAP
        if si < len(col) - 1:
            h += SEC_GAP
    return h


naturals = [BRIEF_Y + col_natural(c) for c in laid]
target = min(max(naturals), BRIEF_TARGET)
REPORT.append("column natural bottoms: %s; justify target %d"
              % (["%d" % n for n in naturals], target))

for ci, col in enumerate(laid):
    x = M + ci * (COLW + GUT)
    y = float(BRIEF_Y)
    n_gaps = sum(len(w) for (_, w) in col) + max(0, len(col) - 1)
    extra = target - naturals[ci]
    add = min(extra / n_gaps, JUSTIFY_CAP) if n_gaps and extra > 0 else 0.0
    REPORT.append("col %d: natural %d, add %.1f px/gap, final bottom %.0f"
                  % (ci + 1, naturals[ci], add, naturals[ci] + add * n_gaps))
    for si, (title, wrapped) in enumerate(col):
        d.rectangle([x, y + 5, x + 8, y + 13], fill=RED)
        d.text((x + 13, y), title, font=SANS_B(17), fill=NAVY)
        d.line([(x, y + HDR_H - 6), (x + COLW, y + HDR_H - 6)], fill=DIV, width=1)
        y += HDR_H
        for lines in wrapped:
            for line in lines:
                draw_rich_line(d, line, x, y)
                y += BRIEF_LH
            y += BRIEF_GAP + add
        if si < len(col) - 1:
            y += SEC_GAP + add
    if y > NUM_DIV_Y - 4:
        REPORT.append("OVERFLOW col %d bottom %.0f hits numbers strip" % (ci + 1, y))

# ---- numbers strip
d.line([(M, NUM_DIV_Y), (W - M, NUM_DIV_Y)], fill=DIV, width=1)
cellw = CW / len(NUMBERS)
for i, (num, cap) in enumerate(NUMBERS):
    cx = M + i * cellw
    d.text((cx + 6, NUM_Y), num, font=SANS_B(30), fill=RED)
    d.text((cx + 6, NUM_Y + 36), cap, font=SANS(11), fill=GREY)
    if i:
        d.line([(cx, NUM_Y + 4), (cx, NUM_Y + 50)], fill=DIV, width=1)

# ---- footer
d.line([(M, FOOT_Y), (W - M, FOOT_Y)], fill=NAVY, width=1)
d.text((M, FOOT_Y + 7), FOOTER_LEFT, font=SANS(12), fill=GREY)
rw = d.textlength(FOOTER_RIGHT, font=SANS(12))
d.text((W - M - rw, FOOT_Y + 7), FOOTER_RIGHT, font=SANS(12), fill=GREY)

out = os.path.join(HERE, "entry.png")
img.save(out, optimize=True)
print("saved", out, img.size)

bad = [r for r in REPORT if r.startswith("OVERFLOW") or r.startswith("COLLISION")]
for r in REPORT:
    print("  " + r)
if bad:
    print("LAYOUT ERRORS: %d" % len(bad))
    sys.exit(1)
print("layout OK")
