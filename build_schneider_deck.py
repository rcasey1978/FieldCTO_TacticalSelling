#!/usr/bin/env python3
"""
Build the Schneider Electric Digital Energy market-analysis deck (.pptx).

16:9 dark theme, two-column core slides (tight bullets + a tailored visual),
footer brand strip + page numbers, full speaker notes embedded. Reuses the
visual system from build_deck.py.

Run:  python3 build_schneider_deck.py
Out:  Schneider-Digital-Energy-Market-Analysis.pptx

All opportunity sizing is illustrative/parameterized (see the market analysis).
"""

import math
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR

# ---- Theme ----------------------------------------------------------------
BG = RGBColor(0x10, 0x10, 0x14)
PANEL = RGBColor(0x1A, 0x1A, 0x2E)
CHIP = RGBColor(0x24, 0x24, 0x3C)
ACCENT = RGBColor(0x00, 0xBC, 0xEB)
ACCENT2 = RGBColor(0x00, 0xA4, 0xFD)
GREEN = RGBColor(0x3D, 0xCF, 0x8E)
TEXT = RGBColor(0xF2, 0xF4, 0xF8)
MUTED = RGBColor(0x9A, 0xA3, 0xB2)
LINE = RGBColor(0x2C, 0x2C, 0x3A)
FONT = "Calibri"

SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.5)

prs = Presentation()
prs.slide_width = SLIDE_W
prs.slide_height = SLIDE_H
BLANK = prs.slide_layouts[6]


# ---- Primitives -----------------------------------------------------------
def new_slide():
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    r.fill.solid(); r.fill.fore_color.rgb = BG; r.line.fill.background()
    r.shadow.inherit = False
    sp = r._element; sp.getparent().remove(sp); s.shapes._spTree.insert(2, sp)
    return s


def add_text(slide, left, top, width, height, runs, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, space_after=6):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for i, para in enumerate(runs):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.space_after = Pt(space_after)
        for (text, size, color, bold) in para:
            run = p.add_run(); run.text = text
            run.font.size = Pt(size); run.font.color.rgb = color
            run.font.bold = bold; run.font.name = FONT
    return tb


def shp(slide, shape, l, t, w, h, fill, line_color=None, line_w=0.75):
    sp = slide.shapes.add_shape(shape, Inches(l), Inches(t), Inches(w), Inches(h))
    sp.shadow.inherit = False
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line_color is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line_color; sp.line.width = Pt(line_w)
    return sp


def stext(sp, text, size, color, bold=True, align=PP_ALIGN.CENTER):
    tf = sp.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.05); tf.margin_right = Inches(0.05)
    tf.margin_top = Inches(0.02); tf.margin_bottom = Inches(0.02)
    p = tf.paragraphs[0]; p.alignment = align
    run = p.add_run(); run.text = text
    run.font.size = Pt(size); run.font.color.rgb = color
    run.font.bold = bold; run.font.name = FONT


def conn(slide, x1, y1, x2, y2, color=ACCENT, w=1.25):
    c = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,
                                   Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = color; c.line.width = Pt(w); c.shadow.inherit = False
    return c


def panel_bg(slide, l, t, w, h):
    return shp(slide, MSO_SHAPE.RECTANGLE, l, t, w, h, PANEL, line_color=LINE, line_w=1)


def bullets_para(items, size, color=TEXT):
    return [[(u"\u2022  ", size, ACCENT, True), (it, size, color, False)] for it in items]


def content_slide(kicker, headline, bullets, notes, visual=None, footer=None):
    s = new_slide()
    add_text(s, Inches(0.6), Inches(0.45), Inches(12.1), Inches(0.4),
             [[(kicker.upper(), 12, ACCENT, True)]])
    shp(s, MSO_SHAPE.RECTANGLE, 0.6, 0.95, 1.4, 0.055, ACCENT)
    add_text(s, Inches(0.6), Inches(1.15), Inches(12.1), Inches(1.1),
             [[(headline, 26, TEXT, True)]])
    shp(s, MSO_SHAPE.RECTANGLE, 0.6, 2.37, 12.13, 0.014, LINE)
    if visual is not None:
        panel_bg(s, 0.6, 2.55, 6.0, 4.3)
        add_text(s, Inches(0.9), Inches(2.78), Inches(5.4), Inches(3.9),
                 bullets_para(bullets, 15.5), space_after=10)
        panel_bg(s, 6.85, 2.55, 5.85, 4.3)
        visual(s, 6.85, 2.55, 5.85, 4.3)
    else:
        panel_bg(s, 0.6, 2.55, 12.1, 4.3)
        add_text(s, Inches(1.0), Inches(2.8), Inches(11.3), Inches(3.9),
                 bullets_para(bullets, 17), space_after=11)
    shp(s, MSO_SHAPE.RECTANGLE, 0.6, 6.96, 12.13, 0.012, LINE)
    note = footer or "Illustrative sizing \u2014 company facts cited in the market analysis."
    add_text(s, Inches(0.6), Inches(7.03), Inches(10.6), Inches(0.32),
             [[("SCHNEIDER \u00b7 DIGITAL ENERGY \u00b7 TECHNOLOGY ANALYSIS", 9, MUTED, True),
               ("      " + note, 9, MUTED, False)]])
    s.notes_slide.notes_text_frame.text = notes
    return s


# ---- Visuals --------------------------------------------------------------
def v_vector_map(s, l, t, w, h):
    """Three vectors -> Cisco+Splunk."""
    rows = [("Port count", "Catalyst IE / 9000 \u00b7 UCS"),
            ("Data layer", "Splunk substrate \u00b7 observability"),
            ("Wireless", "Wi-Fi 6E/7 \u00b7 Private 5G \u00b7 CURWB")]
    pad = 0.4; top = t + 0.45; avail = h - 0.9; gap = 0.3
    bh = (avail - 2 * gap) / 3; x = l + pad; cw = w - 2 * pad
    for i, (a, b) in enumerate(rows):
        y = top + i * (bh + gap)
        stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, cw * 0.42, bh, ACCENT), a, 14, BG)
        shp(s, MSO_SHAPE.RIGHT_ARROW, x + cw * 0.42 + 0.05, y + bh / 2 - 0.1, 0.3, 0.2, ACCENT)
        stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + cw * 0.46, y, cw * 0.54, bh, CHIP, MUTED),
              b, 11.5, TEXT, False)
    add_text(s, Inches(l + pad), Inches(t + h - 0.42), Inches(cw), Inches(0.3),
             [[("Cisco + Splunk attach on every vector", 11, MUTED, False)]], align=PP_ALIGN.CENTER)


def v_stack(s, l, t, w, h):
    layers = [("Connected Products \u2014 meters, relays, drives, sensors", ACCENT2),
              ("Edge Control \u2014 EPMS, Panel Servers, micro-DCs", ACCENT),
              ("Apps / Analytics \u2014 Advisors, DERMS, Foresight", ACCENT2),
              ("Data Cube \u2014 field + ops + enterprise + 3rd-party", ACCENT)]
    n = len(layers); pad = 0.4; top = t + 0.45; avail = h - 0.9; gap = 0.2
    bh = (avail - (n - 1) * gap) / n; x = l + pad; bw = w - 2 * pad
    for i, (lbl, color) in enumerate(layers):
        y = top + (n - 1 - i) * (bh + gap)
        stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, bw, bh, color), lbl, 11.5, BG)
    add_text(s, Inches(l + pad), Inches(t + h - 0.4), Inches(bw), Inches(0.3),
             [[("EcoStruxure \u2014 bottom-up to AI Energy Intelligence", 10.5, MUTED, False)]],
             align=PP_ALIGN.CENTER)


def v_bars(s, l, t, w, h):
    data = [("NAM", 15.4), ("APAC", 10.5), ("W.Eur", 9.3), ("RoW", 4.9)]
    maxv = 17.0; pad = 0.5
    add_text(s, Inches(l + 0.3), Inches(t + 0.12), Inches(w - 0.6), Inches(0.3),
             [[("FY2025 revenue by region (\u20ac B)", 11, MUTED, False)]], align=PP_ALIGN.CENTER)
    base_y = t + h - 0.95; top_y = t + 0.6; plot_h = base_y - top_y
    n = len(data); slot = (w - 2 * pad) / n; bw = slot * 0.5
    for i, (lbl, val) in enumerate(data):
        bx = l + pad + i * slot + (slot - bw) / 2; bh = plot_h * (val / maxv); by = base_y - bh
        shp(s, MSO_SHAPE.RECTANGLE, bx, by, bw, bh, ACCENT if lbl == "NAM" else ACCENT2)
        add_text(s, Inches(bx - 0.25), Inches(by - 0.34), Inches(bw + 0.5), Inches(0.3),
                 [[("\u20ac%.1fB" % val, 12, TEXT, True)]], align=PP_ALIGN.CENTER)
        add_text(s, Inches(bx - 0.3), Inches(base_y + 0.05), Inches(bw + 0.6), Inches(0.3),
                 [[(lbl, 11, MUTED, False)]], align=PP_ALIGN.CENTER)
    conn(s, l + pad - 0.1, base_y, l + w - pad + 0.1, base_y, MUTED, 1.0)
    add_text(s, Inches(l + 0.3), Inches(base_y + 0.42), Inches(w - 0.6), Inches(0.3),
             [[("Cisco theaters: NAM \u2248 N.America \u00b7 EMEA \u2248 W.Eur + RoW slice \u00b7 APJC \u2248 APAC",
                9, MUTED, False)]], align=PP_ALIGN.CENTER)


def v_ports(s, l, t, w, h):
    rows = ["Plant floor / OT access \u2014 Catalyst IE",
            "Campus / building \u2014 Catalyst 9200/9300 UPOE",
            "Aggregation / core \u2014 9400/9500 + SD-Access",
            "Edge data center \u2014 Nexus / UCS / HyperFlex"]
    pad = 0.4; top = t + 0.4; avail = h - 0.85; gap = 0.22
    bh = (avail - (len(rows) - 1) * gap) / len(rows); x = l + pad; cw = w - 2 * pad
    for i, r in enumerate(rows):
        y = top + i * (bh + gap)
        stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, cw, bh, CHIP, MUTED), r, 12, TEXT, False)
    add_text(s, Inches(l + pad), Inches(t + h - 0.4), Inches(cw), Inches(0.3),
             [[("Every device lands on a port \u2014 internal + customer pull-through", 10, MUTED, False)]],
             align=PP_ALIGN.CENTER)


def v_flow(steps, size=12, accent_last=True):
    def draw(s, l, t, w, h):
        n = len(steps); pad = 0.4; ah = 0.26
        top = t + 0.35; avail = h - 0.7
        bh = (avail - (n - 1) * ah) / n
        x = l + pad; bw = w - 2 * pad; cx = l + w / 2; y = top
        for i, st in enumerate(steps):
            hot = accent_last and i == n - 1
            fill = ACCENT if hot else CHIP
            stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, bw, bh, fill,
                      None if hot else MUTED), st, size, BG if hot else TEXT, hot)
            if i < n - 1:
                shp(s, MSO_SHAPE.DOWN_ARROW, cx - 0.16, y + bh + 0.02, 0.32, ah - 0.05, ACCENT)
            y += bh + ah
    return draw


def v_wireless(s, l, t, w, h):
    rows = [("802.15.4 / Zigbee", "sensors (PowerTag)"),
            ("LoRaWAN", "long-range monitoring"),
            ("Wi-Fi", "gateway / campus \u2192 Catalyst/Meraki"),
            ("Private LTE/5G", "factories \u2192 Cisco Private 5G / CURWB")]
    pad = 0.4; top = t + 0.4; avail = h - 0.85; gap = 0.2
    bh = (avail - (len(rows) - 1) * gap) / len(rows); x = l + pad; cw = w - 2 * pad
    for i, (a, b) in enumerate(rows):
        y = top + i * (bh + gap)
        hot = i == 3
        stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, cw * 0.4, bh, ACCENT if hot else CHIP,
                  None if hot else MUTED), a, 11.5, BG if hot else TEXT, hot)
        stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + cw * 0.43, y, cw * 0.57, bh, CHIP, MUTED),
              b, 10.5, TEXT, False)
    add_text(s, Inches(l + pad), Inches(t + h - 0.4), Inches(cw), Inches(0.3),
             [[("Private wireless is the strategic frontier", 10.5, MUTED, False)]],
             align=PP_ALIGN.CENTER)


def v_regions(s, l, t, w, h):
    cards = [("NAM  \u00b7  ~\u20ac15.4B", "Extend the 15-yr Cisco alliance + private wireless", ACCENT),
             ("EMEA  \u00b7  ~\u20ac11\u201313B", "Regulation wedge: NIS2 / CRA / IEC 62443", ACCENT2),
             ("APJC  \u00b7  ~\u20ac10.5B", "Manufacturing: Shanghai 5G + India electrification", ACCENT2)]
    pad = 0.4; top = t + 0.4; avail = h - 0.5; gap = 0.25
    ch = (avail - 2 * gap) / 3; x = l + pad; cw = w - 2 * pad
    for i, (hd, sub, color) in enumerate(cards):
        y = top + i * (ch + gap)
        shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, cw, ch, CHIP, MUTED)
        shp(s, MSO_SHAPE.RECTANGLE, x, y + 0.12, 0.1, ch - 0.24, color)
        add_text(s, Inches(x + 0.28), Inches(y + 0.1), Inches(cw - 0.4), Inches(0.35),
                 [[(hd, 14, color, True)]])
        add_text(s, Inches(x + 0.28), Inches(y + 0.5), Inches(cw - 0.4), Inches(ch - 0.55),
                 [[(sub, 11.5, TEXT, False)]])


def v_plays(s, l, t, w, h):
    plays = ["Expand the alliance arrow (NAM, now)",
             "Regulation = the EMEA wedge",
             "Manufacturing = the APJC wedge",
             "Sell the substrate, not the app",
             "Hold the OT safety boundary"]
    pad = 0.4; top = t + 0.4; avail = h - 0.5; gap = 0.18
    bh = (avail - (len(plays) - 1) * gap) / len(plays); x = l + pad; cw = w - 2 * pad
    for i, p in enumerate(plays):
        y = top + i * (bh + gap)
        hot = i == 0
        stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, x, y, bh, bh, ACCENT if hot else CHIP,
                  None if hot else MUTED), str(i + 1), 13, BG if hot else ACCENT)
        stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, x + bh + 0.15, y, cw - bh - 0.15, bh, CHIP, MUTED),
              p, 12, TEXT, False)


# ---- Title ----------------------------------------------------------------
s = new_slide()
band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(2.5), SLIDE_W, Inches(2.4))
band.fill.solid(); band.fill.fore_color.rgb = PANEL; band.line.fill.background()
band.shadow.inherit = False
add_text(s, Inches(0.8), Inches(2.62), Inches(11.7), Inches(0.5),
         [[("TECHNOLOGY MARKET ANALYSIS", 14, ACCENT, True)]])
add_text(s, Inches(0.8), Inches(3.1), Inches(11.7), Inches(1.0),
         [[("Schneider Electric \u2014 Digital Energy", 36, TEXT, True)]])
add_text(s, Inches(0.8), Inches(4.05), Inches(11.7), Inches(0.6),
         [[("Port count \u00b7 Data layer \u00b7 Wireless  \u2014  across NAM, EMEA, APJC", 19, MUTED, False)]])
_chips = ["Port count", "Data layer", "Wireless"]
_cw, _gap = 2.2, 0.4
_tot = len(_chips) * _cw + (len(_chips) - 1) * _gap
_x0 = (13.333 - _tot) / 2
for _i, _c in enumerate(_chips):
    _x = _x0 + _i * (_cw + _gap)
    stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, _x, 5.3, _cw, 0.6, CHIP, ACCENT, 1.0), _c, 14, ACCENT)
_regs = ["NAM", "EMEA", "APJC"]
_rw, _rg = 1.5, 0.4
_rtot = len(_regs) * _rw + (len(_regs) - 1) * _rg
_rx0 = (13.333 - _rtot) / 2
for _i, _r in enumerate(_regs):
    _x = _rx0 + _i * (_rw + _rg)
    stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, _x, 6.05, _rw, 0.5, ACCENT2), _r, 13, BG)
add_text(s, Inches(0.8), Inches(6.75), Inches(11.7), Inches(0.4),
         [[("Cisco Field CTO / X-Arch lens \u2014 opportunity sizing is illustrative.", 11, MUTED, False)]])
s.notes_slide.notes_text_frame.text = (
    "Framing: Schneider's Digital Energy division attaches networked, data-producing, "
    "increasingly-wireless devices everywhere. This deck reads that footprint through "
    "three vectors a Cisco + Splunk motion can serve \u2014 port count, data layer, wireless "
    "\u2014 across three theaters. All company facts are public and cited in the full "
    "market analysis; opportunity sizing is illustrative.")

# ---- Core slides ----------------------------------------------------------
content_slide(
    "Executive summary",
    "A \u20ac40B device machine \u2014 built on ports, data, and radios",
    ["\u20ac40.2B revenue; Digital Energy = EcoStruxure core",
     "Attaches networked devices to sites + 160+ plants",
     "Three vectors: port count, data layer, wireless",
     "Cisco + Splunk attach on every one",
     "Entry: extend the existing NAM alliance"],
    "The thesis in one slide. Schneider's Digital Energy division is, in effect, a "
    "machine for attaching networked, data-producing, increasingly-wireless devices \u2014 "
    "exactly the surface Cisco + Splunk serve. Land the three vectors and the idea that "
    "each is a Cisco attach point.",
    visual=v_vector_map)

content_slide(
    "The subject",
    "Digital Energy is the commercial core of EcoStruxure",
    ["Inside Energy Management (\u20ac33B of \u20ac40B)",
     "4 domains: Power, Buildings, Grid, Services",
     "3-layer IoT architecture, cloud and/or on-prem",
     "Strategy: the Data Cube \u2192 AI Energy Intelligence",
     "Foresight unifies electrical + mechanical data"],
    "Characterize the subject accurately so the room trusts the analysis. Digital "
    "Energy sits inside Energy Management; EcoStruxure's three layers generate the "
    "ports, data, and radios. The strategic direction is the Data Cube \u2014 a data-"
    "platform story, which is where Splunk lives.",
    visual=v_stack)

content_slide(
    "Footprint & scale",
    "NAM is the anchor; Energy Management is led by data centers",
    ["\u20ac40.2B FY2025, +9% organic growth",
     "NAM ~38% \u2014 the largest theater",
     "164 factories + 85 DCs, >100 countries",
     "Multi-hub: ~80% sales produced in-region",
     "Growth led by Data Centers \u2014 pulls all 3 vectors"],
    "Scale and the single most important demand signal: Energy Management growth is "
    "led by data centers, which pull dense switching, heavy observability, and private "
    "wireless at once \u2014 and that is where the Cisco alliance is already strongest. "
    "Note the 2026 move to four reporting regions when you build the account plan.",
    visual=v_bars)

content_slide(
    "Vector 1 \u00b7 Port count",
    "Every EcoStruxure device lands on a wired port",
    ["EPMS 'interrogates devices across the LAN'",
     "Panel Servers, substations, edge controllers",
     "Micro-DCs = top-of-rack switching",
     "IT/OT convergence across 160+ plants",
     "Internal estate + larger customer pull-through"],
    "Vector 1. The architecture is a data-collection design, so it is port-dense by "
    "nature. Separate the internal estate (Schneider as customer) from customer pull-"
    "through (Schneider specifies Cisco into its customers' sites) \u2014 the latter is the "
    "bigger, stickier prize. Size per named opportunity.",
    visual=v_ports)

content_slide(
    "Vector 2 \u00b7 Data layer",
    "Be the trusted substrate under the Data Cube",
    ["Data Cube: field + ops + enterprise + 3rd-party",
     "Splunk = cross-domain data platform + ITSI",
     "IEC 62443 security analytics (ES + XDR)",
     "ThousandEyes + SD-WAN for edge-to-cloud",
     "Not an app rival \u2014 the plumbing + the SOC view"],
    "Vector 2 and the most important framing in the deck. Schneider OWNS the analytics "
    "layer (Advisors, Foresight, Data Cube). Do NOT position against it. Position Cisco "
    "+ Splunk as the data-movement, observability, and security substrate underneath \u2014 "
    "that gets a seat with their platform architects without a competitive reflex.",
    visual=v_flow(["Field \u00b7 Ops \u00b7 Enterprise \u00b7 3rd-party", "Schneider Data Cube",
                   "Cisco + Splunk substrate"], size=12))

content_slide(
    "Vector 3 \u00b7 Wireless",
    "Multi-protocol today; private 5G is the frontier",
    ["802.15.4/Zigbee sensors; LoRaWAN; Wi-Fi uplinks",
     "Private LTE/5G (CBRS) in smart factories",
     "Shanghai: on-prem 5G core; NAM CBRS pilots",
     "Cisco: Wi-Fi 6E/7, Private 5G, CURWB for OT",
     "Displacement/co-exist vs Celona/Nokia/Ericsson"],
    "Vector 3. Schneider already runs a multi-protocol wireless stack and is pushing "
    "into private cellular. This is displacement/co-existence (Celona/NTT incumbent in "
    "NAM), so lead where Cisco differentiates: deterministic OT backhaul (CURWB) and "
    "single-pane visibility tying wireless to the wired/segmented network and Splunk.",
    visual=v_wireless)

content_slide(
    "By theater",
    "One motion, three regional wedges",
    ["NAM: extend the alliance + private wireless (now)",
     "EMEA: regulation (NIS2 / CRA / IEC 62443)",
     "APJC: manufacturing + electrification",
     "Sequence NAM \u2192 EMEA \u2192 APJC",
     "Watch incumbents + spectrum/sovereignty"],
    "Same motion, different wedge per theater. NAM is warmest (existing alliance + live "
    "CBRS pilots). EMEA leads with compliance deadlines. APJC leads with manufacturing "
    "density and India electrification. Sequence from where trust already exists.",
    visual=v_regions)

content_slide(
    "Competitive reality",
    "The alliance is an asset; the analytics layer is a boundary",
    ["15-yr Cisco alliance: micro-DC on HyperFlex/UCS",
     "EcoStruxure IT \u2194 UCS Manager single pane",
     "Rivals: Aruba, Juniper/Mist, Nokia/Ericsson",
     "Celona incumbent in NAM private-wireless pilots",
     "Schneider owns Advisors/Foresight/Data Cube"],
    "Be honest about the landscape. The 15-year alliance is the door-opener and "
    "credibility anchor. The hard boundary is the application/analytics layer, which "
    "Schneider owns \u2014 reinforce the substrate framing from Vector 2.",
    visual=v_vector_map)

content_slide(
    "Recommendation",
    "Start where trust exists; add two new arrows",
    ["Expand the NAM alliance into an X-Arch play",
     "Add: private wireless for OT",
     "Add: a Splunk observability / SecOps layer",
     "Replicate: EMEA (regulation), APJC (mfg)",
     "One account, one co-authored architecture"],
    "Close with a clear, bounded call to action: begin in NAM on the existing alliance, "
    "extend along private wireless and a Splunk-anchored data layer, then replicate the "
    "pattern into EMEA and APJC. One account, one co-authored architecture, OT-safe.",
    visual=v_plays)

# ---- Appendix -------------------------------------------------------------
s = new_slide()
shp(s, MSO_SHAPE.RECTANGLE, 0.6, 0.9, 0.14, 1.35, ACCENT)
add_text(s, Inches(0.95), Inches(0.95), Inches(11.7), Inches(0.4), [[("APPENDIX", 13, ACCENT, True)]])
add_text(s, Inches(0.95), Inches(1.35), Inches(11.7), Inches(0.9),
         [[("Sizing assumptions & sources", 30, TEXT, True)]])
_toc = ["A1 \u00b7 Sizing model", "A2 \u00b7 Assumptions register", "A3 \u00b7 Sources"]
_cw2 = (11.73 - 2 * 0.3) / 3
for _i, _lbl in enumerate(_toc):
    stext(shp(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.8 + _i * (_cw2 + 0.3), 3.1, _cw2, 0.85, CHIP, MUTED),
          _lbl, 13, TEXT, False)
s.notes_slide.notes_text_frame.text = "Reserve for Q&A; present only if asked."

content_slide(
    "Appendix \u00b7 A1\u2013A2",
    "Sizing is illustrative and parameterized",
    ["249 internal sites (164 factories + 85 DCs)",
     "Site split est. ~22% NAM / ~32% EMEA / ~38% APJC",
     "~1,000\u20131,700 managed ports/site (estimate)",
     "Customer pull-through: 3\u20138\u00d7 internal ports",
     "Separate internal estate from pull-through"],
    "Finance/skeptic detail. Every figure is a parameterized placeholder, not a "
    "Schneider disclosure. Present ranges, validate in discovery, and always separate "
    "Schneider-as-customer (internal) from Schneider-as-channel (pull-through).",
    footer="Appendix \u2014 reserve for Q&A. Illustrative sizing.",
    visual=v_ports)

content_slide(
    "Appendix \u00b7 A3",
    "Sources (public)",
    ["SE FY2025 results; 2026 region re-cast",
     "SE Vigilance Plan 2025 (sites, footprint)",
     "SE Annual Report / Q1 & HY 2026 (Data Cube)",
     "EcoStruxure + Panel Server / wireless guides",
     "Cisco\u2013Schneider alliance brochure + blogs"],
    "All company facts are public and cited in the full market analysis. Direct the "
    "room there for the detailed source list and inline citations.",
    footer="Appendix \u2014 reserve for Q&A.",
    visual=v_vector_map)

# ---- Page numbers (skip title) --------------------------------------------
_total = len(prs.slides._sldIdLst)
for _i, _s in enumerate(prs.slides):
    if _i == 0:
        continue
    add_text(_s, Inches(11.5), Inches(7.03), Inches(1.23), Inches(0.3),
             [[("%d / %d" % (_i + 1, _total), 10, MUTED, False)]], align=PP_ALIGN.RIGHT)

prs.save("Schneider-Digital-Energy-Market-Analysis.pptx")
print("Wrote Schneider-Digital-Energy-Market-Analysis.pptx with", len(prs.slides._sldIdLst), "slides")
