#!/usr/bin/env python3
"""Generate one PNG infographic per team workflow.

Renders 4 standalone PNGs into ./png/ using Pillow. Mirrors the visual
language of the HTML versions (purple gradient header, numbered step
cards, role/tool/time tags). Re-run after editing the workflow data
below or after changing the layout.
"""

from __future__ import annotations
import os
import textwrap
from dataclasses import dataclass, field
from PIL import Image, ImageDraw, ImageFont

# ---------- paths ----------
HERE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(HERE, "png")
os.makedirs(OUT_DIR, exist_ok=True)

# ---------- fonts ----------
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
DEJAVU_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def F(size, bold=False):
    return ImageFont.truetype(DEJAVU_BOLD if bold else DEJAVU, size)

# ---------- palette ----------
PURPLE_A = (102, 126, 234)   # #667eea
PURPLE_B = (118, 75, 162)    # #764ba2
NAVY_A   = (30, 60, 114)     # #1e3c72
NAVY_B   = (42, 82, 152)     # #2a5298
WHITE    = (255, 255, 255)
DARK     = (51, 51, 51)
GREY     = (108, 117, 125)
LIGHT_BG = (248, 249, 250)
SHADOW   = (0, 0, 0, 28)

TAG_COLORS = {
    "role":   ((237, 233, 254), (91, 33, 182)),
    "tool":   ((219, 234, 254), (30, 64, 175)),
    "time":   ((220, 252, 231), (22, 101, 52)),
    "output": ((254, 243, 199), (146, 64, 14)),
}

# ---------- layout constants ----------
W = 1400
PAD = 60
CARD_PAD = 28
CARD_RADIUS = 14
CIRCLE_D = 64
GAP_STEP = 18

# ---------- data ----------
@dataclass
class Step:
    title: str
    tags: list[tuple[str, str]]   # (kind, label)
    bullets: list[str]

@dataclass
class Workflow:
    slug: str
    num: str
    title: str
    subtitle: str
    chips: list[str]
    steps: list[Step]
    footer: str
    accent: tuple[int, int, int] = PURPLE_A


WORKFLOWS = [
    Workflow(
        slug="content-creation",
        num="WORKFLOW 01",
        title="Content Creation Workflow",
        subtitle="From weekly theme to published post — repeatable pipeline that turns the content calendar into finished assets.",
        chips=["~4 hrs per batch", "Batch 2 weeks ahead", "Strategist + Designer + Copywriter"],
        accent=PURPLE_A,
        steps=[
            Step("Pick the week's theme from the calendar",
                 [("role","Strategist"),("tool","index.html"),("time","15 min"),("output","Theme brief")],
                 ["Open content calendar and identify active week (1: ROI · 2: Expertise · 3: Trust · 4: Conversion).",
                  "Copy Monday / Wednesday / Friday post slots + newsletter angle into the working doc.",
                  "Confirm CTA destination — default calendly.com/versassist/30min."]),
            Step("Draft the hook + body copy",
                 [("role","Copywriter"),("tool","Google Docs"),("time","45 min / post"),("output","Approved copy")],
                 ["Use the hook listed in the calendar card (e.g. 'Direct cost comparison').",
                  "Match format: carousel = 5 short slides; video = 30–60s script; infographic = headline + 5 bullets.",
                  "End every post with the listed CTA — don't invent new ones."]),
            Step("Design the asset",
                 [("role","Designer"),("tool","Canva / Figma"),("time","30–60 min / post"),("output","PNG / MP4")],
                 ["Use VersAssist logo v2 and the calendar's gradient (#667eea → #764ba2).",
                  "Export sized for LinkedIn (1200×1200), Facebook (1200×630), Instagram (1080×1080 / 1080×1920).",
                  "Save to /content/<week>/<day>/ in Drive."]),
            Step("Internal review",
                 [("role","Strategist"),("time","20 min / post"),("output","Approved / revise")],
                 ["Check against the week's theme — does the post sell the right outcome?",
                  "Confirm CTA + UTM are present.",
                  "One round of revisions max; if a 2nd is needed, escalate to founder."]),
            Step("Hand off to scheduling",
                 [("role","Strategist"),("tool","Buffer / Meta Suite"),("time","15 min"),("output","Queued posts")],
                 ["Drop final copy + asset into the scheduling tool (see Social Posting workflow).",
                  "Mark the calendar row 'Scheduled' with the publish date/time."]),
        ],
        footer="VersAssist · Workflow 01 of 04 · Content Creation",
    ),
    Workflow(
        slug="client-onboarding",
        num="WORKFLOW 02",
        title="Client Onboarding & Sales",
        subtitle="Calendly booking to active client on the 4-step delegation system (Audit → Match → Systematize → Scale).",
        chips=["30–40% booking → client", "5–6 bookings / week", "Drives $18,500/mo goal"],
        accent=(240, 147, 251),
        steps=[
            Step("Lead booked — pre-call prep",
                 [("role","Sales lead"),("tool","Calendly · CRM"),("time","10 min"),("output","Prep note")],
                 ["Log lead in CRM. Capture which post/newsletter the UTM came from.",
                  "Skim their LinkedIn / website — note industry and likely time-drains.",
                  "Send auto-reminder 24h before with: 'What's the #1 task draining your week?'"]),
            Step("Discovery call (30 min)",
                 [("role","Sales lead"),("tool","Zoom / Meet"),("time","30 min"),("output","Audit summary")],
                 ["Step 1 · Audit: what's draining your time? Get specific hours/week per task.",
                  "Run ROI math live: hours × their hourly value vs. $15–25/hr VA cost.",
                  "Surface objections (training time · control · cost · 'basic tasks only').",
                  "End with proposed VA match + price + start date."]),
            Step("Proposal & close",
                 [("role","Sales lead"),("tool","PDF / DocuSign"),("time","Same day"),("output","Signed agreement")],
                 ["Send proposal within 4h of the call — package, hours, pricing, start date.",
                  "Include 1 testimonial from the same industry where possible.",
                  "Follow up at 24h, 72h, and 7 days if not signed. Stop after 3 nudges."]),
            Step("Step 2 · Match the VA",
                 [("role","Ops lead"),("time","2–3 days"),("output","Assigned VA")],
                 ["Match against audit: skills, timezone, industry experience.",
                  "Brief the VA with audit summary before introductions.",
                  "Schedule a 3-way kickoff call within 5 business days of signing."]),
            Step("Step 3 · Systematize (Weeks 1–4)",
                 [("role","VA + Ops"),("time","3 hrs wk 1 · 1 hr/wk wk 2–4"),("output","SOPs + dashboards")],
                 ["Week 1: 3-hour training session, document each delegated task as an SOP.",
                  "Weeks 2–4: 1 hr/week refinement, plug in automation (filters, scheduling, canned responses).",
                  "Stand up client dashboard for visibility — time tracking + invoicing."]),
            Step("Step 4 · Scale (Month 2+)",
                 [("role","Account manager"),("time","Monthly review"),("output","Expansion plan")],
                 ["Monthly check-in: hours saved, revenue impact, next tasks to delegate.",
                  "Trigger upsell when client crosses 20 hrs/week saved — add hours or a 2nd VA.",
                  "Capture testimonial at 3-month mark for Wednesday testimonial slot."]),
        ],
        footer="VersAssist · Workflow 02 of 04 · Client Onboarding & Sales",
    ),
    Workflow(
        slug="social-posting",
        num="WORKFLOW 03",
        title="Social Posting & Scheduling",
        subtitle="How approved assets become scheduled posts with the right UTMs, hashtags, and platform formatting.",
        chips=["3 posts / week", "1 newsletter / week", "UTM everything"],
        accent=(16, 185, 129),
        steps=[
            Step("Build the UTM-tagged Calendly link",
                 [("role","Scheduler"),("tool","UTM builder"),("time","2 min"),("output","Tracked URL")],
                 ["Base: https://calendly.com/versassist/30min",
                  "utm_source = linkedin · facebook · instagram · newsletter",
                  "utm_medium = social · email",
                  "utm_campaign = w<1-4>-<monday|wednesday|friday|newsletter>",
                  "utm_content = post hook (e.g. roi-carousel)"]),
            Step("Format per platform",
                 [("role","Scheduler"),("time","10 min / post"),("output","3 platform variants")],
                 ["LinkedIn: hook in line 1, line breaks every 1–2 sentences, 3 hashtags max.",
                  "Facebook: conversational tone, ask a question at the end.",
                  "Instagram: emoji-led hook, 8–15 hashtags in first comment, alt text on every image.",
                  "Carousels: upload slides in order; first slide must work as a thumbnail."]),
            Step("Schedule in the tool",
                 [("role","Scheduler"),("tool","Meta Business Suite · Buffer · Hootsuite"),("time","5 min / post"),("output","Queued")],
                 ["Queue to cadence: Mon 9am · Wed 12pm · Fri 4pm local.",
                  "Double-check the asset rendered correctly in the preview.",
                  "Tick the calendar row 'Scheduled' with the publish timestamp."]),
            Step("Publish-day monitoring",
                 [("role","Community manager"),("time","≤ 2h reply SLA"),("output","Engaged thread")],
                 ["Reply to every comment + DM within 2 hours of going live.",
                  "Friday polls: actively reply with task-specific solutions and a soft CTA.",
                  "Save high-signal replies as future testimonial fodder."]),
        ],
        footer="VersAssist · Workflow 03 of 04 · Social Posting & Scheduling",
    ),
    Workflow(
        slug="internal-ops",
        num="WORKFLOW 04",
        title="Internal Ops — Reporting, QA & Handoffs",
        subtitle="Daily / weekly / monthly heartbeat keeping the content engine and client delivery on track toward $18,500/month.",
        chips=["Daily · Weekly · Monthly", "KPI-driven", "Closes the loop"],
        accent=(245, 158, 11),
        steps=[
            Step("Daily morning · 09:00",
                 [("role","Community manager"),("time","20 min"),("output","Inbox zero")],
                 ["Sweep DMs + comments from the prior day.",
                  "Hot leads → log in CRM, hand off to Sales lead with full context.",
                  "Confirm today's scheduled post rendered correctly."]),
            Step("Daily afternoon · 14:00",
                 [("role","Community manager"),("time","15 min"),("output","Replies ≤ 2h")],
                 ["Reply to all comments/DMs from morning post within the 2h SLA.",
                  "Flag anything that needs founder/ops attention."]),
            Step("Daily EOD · 17:30",
                 [("role","Ops lead"),("time","10 min"),("output","Daily log")],
                 ["Log Calendly bookings, replies handled, and blockers in the standup doc.",
                  "Confirm tomorrow's post is queued and asset preview is correct."]),
            Step("Weekly review · Friday 16:00",
                 [("role","Ops lead"),("time","45 min"),("output","Weekly report")],
                 ["Performance: engagement (3–5%), newsletter open (25–30%), bookings (5–6).",
                  "QA: spot-check 1 post per platform; review SOPs; verify VA time-tracking.",
                  "Handoffs: Strategist→Scheduler, Sales→Ops, Ops→Account mgmt.",
                  "Double down on best post; pause or rework worst."]),
            Step("Monthly · 1st Monday — Pull the numbers",
                 [("role","Ops lead"),("time","45 min"),("output","Dashboard snapshot")],
                 ["Revenue vs. $18,500 goal · active clients (8–12) · booking → client rate (30–40%).",
                  "Top 3 and bottom 3 posts by booking conversion.",
                  "Newsletter performance trend (open + click)."]),
            Step("Monthly · Decide what changes",
                 [("role","Founder + Ops"),("time","60 min"),("output","Next-month plan")],
                 ["Under booking target → shift budget into highest-converting post type.",
                  "Under conversion target → tighten proposal turnaround & objection handling.",
                  "Over capacity → activate Week 4 scarcity messaging earlier."]),
            Step("Monthly · Update calendar & SOPs",
                 [("role","Strategist"),("time","30 min"),("output","Updated index.html + workflows")],
                 ["Adjust week themes/hooks based on what converted.",
                  "Update workflow infographics if a step changed — these are the source of truth."]),
        ],
        footer="VersAssist · Workflow 04 of 04 · Internal Ops",
    ),
]

# ---------- helpers ----------
def measure(draw, text, font):
    bbox = draw.textbbox((0, 0), text, font=font)
    return bbox[2] - bbox[0], bbox[3] - bbox[1]

def wrap_text(draw, text, font, max_w):
    """Word-wrap to fit max_w, return list of lines."""
    words = text.split()
    lines, current = [], ""
    for word in words:
        trial = (current + " " + word).strip()
        w, _ = measure(draw, trial, font)
        if w <= max_w or not current:
            current = trial
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines

def draw_gradient(img, x0, y0, x1, y1, c1, c2, horizontal=True):
    """Draw a linear gradient rectangle on image."""
    px = img.load()
    width = x1 - x0
    height = y1 - y0
    for i in range(width if horizontal else height):
        t = i / max(1, (width if horizontal else height) - 1)
        r = int(c1[0] + (c2[0] - c1[0]) * t)
        g = int(c1[1] + (c2[1] - c1[1]) * t)
        b = int(c1[2] + (c2[2] - c1[2]) * t)
        if horizontal:
            for y in range(y0, y1):
                if 0 <= x0+i < img.width and 0 <= y < img.height:
                    px[x0+i, y] = (r, g, b)
        else:
            for x in range(x0, x1):
                if 0 <= x < img.width and 0 <= y0+i < img.height:
                    px[x, y0+i] = (r, g, b)

def rounded_rect(draw, xy, radius, fill=None, outline=None, width=1):
    draw.rounded_rectangle(xy, radius=radius, fill=fill, outline=outline, width=width)

def draw_circle_number(img, draw, cx, cy, d, num, accent):
    """Draw a gradient-filled circle with a number inside."""
    r = d // 2
    # Simple flat fill (gradient on a circle is overkill); use accent color
    draw.ellipse((cx - r, cy - r, cx + r, cy + r), fill=accent)
    font = F(26, bold=True)
    txt = str(num)
    tw, th = measure(draw, txt, font)
    draw.text((cx - tw / 2, cy - th / 2 - 2), txt, fill=WHITE, font=font)

def draw_tag(draw, x, y, kind, label):
    bg, fg = TAG_COLORS.get(kind, ((230,230,230), (60,60,60)))
    font = F(13, bold=True)
    tw, th = measure(draw, label, font)
    pad_x, pad_y = 12, 6
    w = tw + pad_x * 2
    h = th + pad_y * 2
    rounded_rect(draw, (x, y, x + w, y + h), radius=h // 2, fill=bg)
    draw.text((x + pad_x, y + pad_y - 2), label, fill=fg, font=font)
    return w, h

# ---------- card height calculation ----------
def compute_step_height(draw, step, content_w):
    """Measure the height a step card needs."""
    inner_w = content_w - CARD_PAD * 2 - CIRCLE_D - 20  # text column width
    title_font = F(20, bold=True)
    body_font = F(15)
    tag_font = F(13, bold=True)

    title_lines = wrap_text(draw, step.title, title_font, inner_w)
    h = CARD_PAD
    h += len(title_lines) * 28
    h += 10
    # tags: assume single row but wrap if needed
    tag_widths = []
    for kind, label in step.tags:
        tw, _ = measure(draw, label, tag_font)
        tag_widths.append(tw + 24)
    # pack tags into rows
    rows, row_w = 1, 0
    for w in tag_widths:
        if row_w + w + 8 > inner_w and row_w > 0:
            rows += 1
            row_w = w
        else:
            row_w += w + 8
    h += rows * 32
    h += 8
    for b in step.bullets:
        lines = wrap_text(draw, "• " + b, body_font, inner_w - 10)
        h += len(lines) * 22
        h += 4
    h += CARD_PAD
    # ensure at least circle diameter fits
    return max(h, CIRCLE_D + CARD_PAD * 2)

# ---------- step card render ----------
def render_step(img, draw, x, y, w, step, idx, accent):
    h = compute_step_height(draw, step, w)
    # shadow
    shadow_img = Image.new("RGBA", (w + 20, h + 20), (0,0,0,0))
    sdraw = ImageDraw.Draw(shadow_img)
    sdraw.rounded_rectangle((10, 10, w + 10, h + 10), radius=CARD_RADIUS, fill=(0,0,0,30))
    shadow_img = shadow_img.filter(__import__("PIL.ImageFilter", fromlist=["GaussianBlur"]).GaussianBlur(6))
    img.alpha_composite(shadow_img, (x - 10, y - 5))
    # card body
    rounded_rect(draw, (x, y, x + w, y + h), radius=CARD_RADIUS, fill=WHITE)
    # left accent stripe
    stripe_w = 6
    draw.rectangle((x, y + CARD_RADIUS, x + stripe_w, y + h - CARD_RADIUS), fill=accent)
    rounded_rect(draw, (x, y, x + stripe_w + CARD_RADIUS, y + CARD_RADIUS*2 + 1), radius=CARD_RADIUS, fill=accent)
    rounded_rect(draw, (x, y + h - CARD_RADIUS*2 - 1, x + stripe_w + CARD_RADIUS, y + h), radius=CARD_RADIUS, fill=accent)
    # cover stripe overflow
    draw.rectangle((x + stripe_w, y + 1, x + CARD_RADIUS + 6, y + h - 1), fill=WHITE)

    # number circle
    cx = x + CARD_PAD + CIRCLE_D // 2 + 6
    cy = y + CARD_PAD + CIRCLE_D // 2
    draw_circle_number(img, draw, cx, cy, CIRCLE_D, idx, accent)

    # text column
    tx = x + CARD_PAD + CIRCLE_D + 20
    ty = y + CARD_PAD
    inner_w = w - (tx - x) - CARD_PAD

    title_font = F(20, bold=True)
    title_lines = wrap_text(draw, step.title, title_font, inner_w)
    for line in title_lines:
        draw.text((tx, ty), line, fill=NAVY_A, font=title_font)
        ty += 28
    ty += 6

    # tags
    cur_x = tx
    row_h = 0
    for kind, label in step.tags:
        tag_font = F(13, bold=True)
        tw, _ = measure(draw, label, tag_font)
        tag_w = tw + 24
        if cur_x + tag_w > tx + inner_w:
            cur_x = tx
            ty += 32
        tw_d, th_d = draw_tag(draw, cur_x, ty, kind, label)
        cur_x += tw_d + 8
        row_h = th_d
    ty += row_h + 14

    # bullets
    body_font = F(15)
    for b in step.bullets:
        lines = wrap_text(draw, "• " + b, body_font, inner_w - 10)
        for line in lines:
            draw.text((tx, ty), line, fill=DARK, font=body_font)
            ty += 22
        ty += 4

    return h

# ---------- main render ----------
def render_workflow(wf: Workflow):
    # First, measure: compute total height
    measure_img = Image.new("RGB", (W, 10), WHITE)
    mdraw = ImageDraw.Draw(measure_img)
    content_w = W - PAD * 2
    step_heights = [compute_step_height(mdraw, s, content_w) for s in wf.steps]
    body_h = sum(step_heights) + GAP_STEP * (len(wf.steps) - 1)

    # header height
    header_h = 240
    footer_h = 70
    H = header_h + 40 + body_h + 40 + footer_h

    img = Image.new("RGBA", (W, H), (255, 255, 255, 255))

    # background body
    draw_bg = ImageDraw.Draw(img)

    # header gradient (navy)
    draw_gradient(img, 0, 0, W, header_h, NAVY_A, NAVY_B, horizontal=True)

    draw = ImageDraw.Draw(img)

    # header text
    eyebrow_font = F(16, bold=True)
    title_font = F(44, bold=True)
    sub_font = F(20)
    chip_font = F(15, bold=True)

    # eyebrow
    eb = wf.num
    tw, _ = measure(draw, eb, eyebrow_font)
    draw.text(((W - tw) // 2, 38), eb, fill=(255,255,255,220), font=eyebrow_font)

    # title
    title_lines = wrap_text(draw, wf.title, title_font, W - 200)
    ty = 66
    for line in title_lines:
        tw, _ = measure(draw, line, title_font)
        draw.text(((W - tw) // 2, ty), line, fill=WHITE, font=title_font)
        ty += 54

    # subtitle
    sub_lines = wrap_text(draw, wf.subtitle, sub_font, W - 240)
    ty += 4
    for line in sub_lines:
        tw, _ = measure(draw, line, sub_font)
        draw.text(((W - tw) // 2, ty), line, fill=(255,255,255,235), font=sub_font)
        ty += 28

    # chips
    ty += 14
    chip_h = 34
    chip_pad = 18
    chip_widths = [measure(draw, c, chip_font)[0] + chip_pad * 2 for c in wf.chips]
    total_w = sum(chip_widths) + 12 * (len(wf.chips) - 1)
    cx = (W - total_w) // 2
    chip_bg = (90, 120, 175)  # solid color that reads as "translucent" over navy gradient
    for c, cw in zip(wf.chips, chip_widths):
        rounded_rect(draw, (cx, ty, cx + cw, ty + chip_h), radius=chip_h // 2, fill=chip_bg)
        draw.text((cx + chip_pad, ty + 7), c, fill=WHITE, font=chip_font)
        cx += cw + 12

    # body background (subtle)
    draw.rectangle((0, header_h, W, H - footer_h), fill=LIGHT_BG)

    # steps
    sy = header_h + 40
    for i, step in enumerate(wf.steps):
        h = render_step(img, draw, PAD, sy, content_w, step, i + 1, wf.accent)
        sy += h
        if i < len(wf.steps) - 1:
            # connector: downward triangle (DejaVu renders this glyph well)
            arrow_font = F(22, bold=True)
            tw, th = measure(draw, "▼", arrow_font)
            draw.text(((W - tw) // 2, sy - 2), "▼", fill=wf.accent, font=arrow_font)
            sy += GAP_STEP

    # footer
    fy = H - footer_h
    draw.rectangle((0, fy, W, H), fill=NAVY_A)
    foot_font = F(15)
    tw, _ = measure(draw, wf.footer, foot_font)
    draw.text(((W - tw) // 2, fy + (footer_h - 18) // 2), wf.footer, fill=(255,255,255,230), font=foot_font)

    out = os.path.join(OUT_DIR, f"{wf.slug}.png")
    img.convert("RGB").save(out, "PNG", optimize=True)
    return out, (W, H)


if __name__ == "__main__":
    for wf in WORKFLOWS:
        path, (w, h) = render_workflow(wf)
        print(f"  ✓ {path}  ({w}×{h})")
