from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt

# ── Colour palette ──────────────────────────────────────────────────────────
DARK_BLUE   = RGBColor(0x1F, 0x39, 0x64)   # titles / headers
MID_BLUE    = RGBColor(0x2E, 0x6D, 0xB4)   # accents
LIGHT_BLUE  = RGBColor(0xD6, 0xE4, 0xF7)   # table header fill
WHITE       = RGBColor(0xFF, 0xFF, 0xFF)
DARK_GRAY   = RGBColor(0x40, 0x40, 0x40)   # body text
LIGHT_GRAY  = RGBColor(0xF2, 0xF2, 0xF2)   # table row fill
MID_GRAY    = RGBColor(0xBF, 0xBF, 0xBF)   # table borders

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)

BLANK = prs.slide_layouts[6]   # completely blank layout


def add_slide():
    return prs.slides.add_slide(BLANK)


def rect(slide, l, t, w, h, fill=None, line=None):
    shape = slide.shapes.add_shape(1, Inches(l), Inches(t), Inches(w), Inches(h))
    shape.line.fill.background()
    if fill:
        shape.fill.solid()
        shape.fill.fore_color.rgb = fill
    else:
        shape.fill.background()
    if line:
        shape.line.color.rgb = line
        shape.line.width = Pt(0.75)
    else:
        shape.line.fill.background()
    return shape


def txbox(slide, text, l, t, w, h,
          size=18, bold=False, color=DARK_GRAY,
          align=PP_ALIGN.LEFT, wrap=True):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = wrap
    p  = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size  = Pt(size)
    run.font.bold  = bold
    run.font.color.rgb = color
    return tb


def header_bar(slide, title, subtitle=None):
    """Dark blue top bar with title (and optional subtitle)."""
    rect(slide, 0, 0, 13.33, 1.35, fill=DARK_BLUE)
    txbox(slide, title, 0.4, 0.12, 12.5, 0.7,
          size=32, bold=True, color=WHITE, align=PP_ALIGN.LEFT)
    if subtitle:
        txbox(slide, subtitle, 0.4, 0.78, 12.5, 0.45,
              size=16, color=RGBColor(0xB0, 0xC8, 0xEA), align=PP_ALIGN.LEFT)


def bullet_block(slide, lines, l, t, w, h, size=17, indent=False):
    """Multi-line bullet block. Lines starting with '•' are bullets."""
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    first = True
    for line in lines:
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = PP_ALIGN.LEFT
        if line.startswith("•• "):
            p.level = 1
            text = "   " + line[3:]
        elif line.startswith("• "):
            p.level = 0
            text = line
        else:
            p.level = 0
            text = line
        run = p.add_run()
        run.text = text
        run.font.size  = Pt(size)
        run.font.color.rgb = DARK_GRAY
        if not line.startswith("•"):
            run.font.bold = True
            run.font.color.rgb = DARK_BLUE


# ════════════════════════════════════════════════════════════════════════════
# Slide 1 — Title
# ════════════════════════════════════════════════════════════════════════════
s1 = add_slide()
rect(s1, 0, 0, 13.33, 7.5, fill=DARK_BLUE)
rect(s1, 0, 3.8, 13.33, 3.7, fill=MID_BLUE)

txbox(s1, "Medical AI Scientist", 1, 1.2, 11.33, 1.2,
      size=44, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
txbox(s1, "Autonomous ML Research for Disease Prediction", 1, 2.5, 11.33, 0.7,
      size=24, color=RGBColor(0xB0, 0xC8, 0xEA), align=PP_ALIGN.CENTER)
txbox(s1, "Status Meeting  |  April 2026", 1, 4.3, 11.33, 0.6,
      size=18, color=WHITE, align=PP_ALIGN.CENTER)
txbox(s1, "Research Group — Ben Gurion University / University of Leeds",
      1, 5.0, 11.33, 0.5, size=16,
      color=RGBColor(0xB0, 0xC8, 0xEA), align=PP_ALIGN.CENTER)


# ════════════════════════════════════════════════════════════════════════════
# Slide 2 — Research Goal
# ════════════════════════════════════════════════════════════════════════════
s2 = add_slide()
header_bar(s2, "Research Goal")

# Two boxes side by side
rect(s2, 0.4, 1.55, 5.9, 5.4, fill=LIGHT_BLUE)
rect(s2, 7.0, 1.55, 5.9, 5.4, fill=RGBColor(0xE8, 0xF5, 0xE9))

txbox(s2, "What We Are Building", 0.6, 1.65, 5.5, 0.5,
      size=15, bold=True, color=DARK_BLUE)
bullet_block(s2, [
    "• An autonomous AI research scientist",
    "• specialised for clinical medicine",
    "• ",
    "• Takes a medical dataset as input",
    "• Runs the full research pipeline:",
    "••  Literature review",
    "••  Hypothesis generation & iteration",
    "••  Experimentation",
    "••  Optimisation",
    "• Beats SOTA on disease prediction tasks",
], 0.6, 2.2, 5.5, 4.5, size=16)

txbox(s2, "Publication Goal", 7.2, 1.65, 5.5, 0.5,
      size=15, bold=True, color=RGBColor(0x2E, 0x7D, 0x32))
bullet_block(s2, [
    "• Two publications:",
    "••  The framework itself",
    "••  Problem-specific results",
    "      that beat SOTA",
    "• ",
    "• Demonstrate generalisability",
    "• across multiple disease prediction",
    "• problems and datasets",
], 7.2, 2.2, 5.5, 4.5, size=16)


# ════════════════════════════════════════════════════════════════════════════
# Slide 3 — Related Work
# ════════════════════════════════════════════════════════════════════════════
s3 = add_slide()
header_bar(s3, "Related Work", "Autonomous AI Scientist Systems")

txbox(s3, "Pipeline coverage:  ✓ fully automated   ~ human input required",
      0.4, 1.43, 12.5, 0.37, size=11, bold=False, color=MID_BLUE)

# 12 columns:
#   System | Venue & Year | Setup & API Cost | Beats SOTA | Code | Contribution |
#   Lit. Review | Hypothesis | Coding | Evaluation | Optimisation | Paper Writing
# "Setup"    = ease of installation / configuration (Low / Medium / High)
# "API Cost" = total LLM API spend per complete run (idea → experiments → paper);
#              experiment-only cost (our case) will be lower — no writing step
col_w = [2.0, 1.55, 1.45, 0.70, 0.58, 2.0, 0.68, 0.68, 0.68, 0.68, 0.68, 0.68]
col_x = [0.35]
for w in col_w[:-1]:
    col_x.append(col_x[-1] + w + 0.02)

text_headers = ["System", "Venue &\nYear", "Setup &\nAPI Cost", "Beats\nSOTA", "Code",
                "Unique Contribution",
                "Lit.\nReview", "Hypothesis", "Coding", "Evaluation", "Optimisation", "Paper\nWriting"]

# row format:
#   [name, arxiv_id, arxiv_url, venue_year, setup_cost, beats_sota, code, contribution,
#    lit_rev, hypothesis, coding, evaluation, optimisation, writing]
# Pipeline values: "✓" (automated) or "~" (human input required)
rows = [
    ["AI Scientist v1",
     "arXiv:2408.06292", "https://arxiv.org/abs/2408.06292",
     "arXiv  2024",      "Medium | ~$15",    "No",               "Yes",
     "First end-to-end automated pipeline; automated LLM peer review",
     "✓","✓","✓","✓","~","✓"],
    ["AI Scientist v2",
     "arXiv:2504.08066", "https://arxiv.org/abs/2504.08066",
     "ICLR 2025 wkshp",  "Medium | ~$20–25", "No",               "Yes",
     "Template-free tree search; first AI paper to pass real peer review",
     "✓","✓","✓","✓","✓","✓"],
    ["AI-Researcher",
     "arXiv:2505.18705", "https://arxiv.org/abs/2505.18705",
     "NeurIPS 2025",     "Medium | n/a",     "Approaches human", "Yes",
     "Bidirectional math↔code mapping; Scientist-Bench benchmark",
     "✓","✓","✓","✓","✓","✓"],
    ["DeepScientist",
     "arXiv:2509.26603", "https://arxiv.org/abs/2509.26603",
     "ICLR 2026 Top 10", "High | GPU only",  "Yes (+183%)",      "Yes",
     "Discovery as Bayesian optimisation with Findings Memory",
     "✓","✓","✓","✓","✓","✓"],
    ["Agent Laboratory",
     "arXiv:2501.04227", "https://arxiv.org/abs/2501.04227",
     "arXiv  2025",      "Low  | ~$2–5",     "Yes",              "Yes (MIT)",
     "Human-in-the-loop co-pilot; AgentRxiv shared knowledge store",
     "✓","~","✓","✓","✓","✓"],
    ["Medical AI Scientist",
     "arXiv:2603.28589", "https://arxiv.org/abs/2603.28589",
     "arXiv  2026",      "High | N/A",       "Yes",              "No",
     "First medical-specialised system; clinician–engineer co-reasoning; Med-AI Bench",
     "✓","✓","✓","✓","✓","✓"],
]

hdr_h   = 0.72
row_h   = 0.55
t_start = 1.84

GREEN  = RGBColor(0x1B, 0x7A, 0x3E)
ORANGE = RGBColor(0xD4, 0x6A, 0x0A)
RED    = RGBColor(0xC0, 0x39, 0x2B)
LINK   = MID_BLUE

# Header row — pipeline columns (index >= 6) use a lighter blue to group them visually
for hi, (hdr_text, cw, cx) in enumerate(zip(text_headers, col_w, col_x)):
    hdr_fill = MID_BLUE if hi >= 6 else DARK_BLUE
    rect(s3, cx, t_start, cw, hdr_h, fill=hdr_fill, line=WHITE)
    tb = s3.shapes.add_textbox(Inches(cx + 0.04), Inches(t_start + 0.06),
                                Inches(cw - 0.08), Inches(hdr_h - 0.08))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = hdr_text
    run.font.size = Pt(10)
    run.font.bold = True
    run.font.color.rgb = WHITE

# Data rows
for ri, row in enumerate(rows):
    if ri == 5:
        fill = RGBColor(0xFF, 0xF3, 0xCD)   # yellow tint — medical-specific (our reference)
    else:
        fill = LIGHT_GRAY if ri % 2 == 0 else WHITE
    ty = t_start + hdr_h + row_h * ri

    for cw, cx in zip(col_w, col_x):
        rect(s3, cx, ty, cw, row_h, fill=fill, line=MID_GRAY)

    # System cell: hyperlinked name + arXiv ID below
    tb_name = s3.shapes.add_textbox(
        Inches(col_x[0] + 0.04), Inches(ty + 0.04),
        Inches(col_w[0] - 0.08), Inches(0.24))
    pn = tb_name.text_frame.paragraphs[0]
    rn = pn.add_run()
    rn.text = row[0]
    rn.hyperlink.address = row[2]
    rn.font.size = Pt(10)
    rn.font.bold = True
    rn.font.underline = True
    rn.font.color.rgb = LINK

    tb_ref = s3.shapes.add_textbox(
        Inches(col_x[0] + 0.04), Inches(ty + 0.31),
        Inches(col_w[0] - 0.08), Inches(0.18))
    pr = tb_ref.text_frame.paragraphs[0]
    rr = pr.add_run()
    rr.text = row[1]
    rr.font.size = Pt(8)
    rr.font.color.rgb = DARK_GRAY

    # Text columns: venue_year(3), setup_cost(4), beats_sota(5), code(6), contribution(7)
    for ci, (cell, cw, cx) in enumerate(zip(row[3:8], col_w[1:6], col_x[1:6])):
        color = DARK_GRAY
        if ci == 2 and "Yes" in cell:   # Beats SOTA
            color = GREEN
        if ci == 3:                      # Code
            color = GREEN if cell.startswith("Yes") else RED
        txbox(s3, cell, cx + 0.04, ty + 0.07, cw - 0.08, row_h - 0.12,
              size=9, color=color)

    # Pipeline columns: lit_rev, hypothesis, coding, evaluation, optimisation, writing (row[8:14])
    for cell, cw, cx in zip(row[8:14], col_w[6:], col_x[6:]):
        color = GREEN if cell == "✓" else ORANGE
        txbox(s3, cell, cx + 0.04, ty + 0.06, cw - 0.08, row_h - 0.1,
              size=15, bold=True, color=color, align=PP_ALIGN.CENTER)

# Footnote
note_y = t_start + hdr_h + row_h * 6 + 0.07
txbox(s3, "~ Agent Laboratory: user provides the research idea (not autonomous ideation)  |  "
          "API Cost = total LLM spend per complete run incl. paper writing; experiment-only cost (our use) will be lower",
      0.35, note_y, 12.63, 0.38, size=9, color=DARK_GRAY)


# ════════════════════════════════════════════════════════════════════════════
# Slide 4 — Research Plan
# ════════════════════════════════════════════════════════════════════════════
s4 = add_slide()
header_bar(s4, "Research Plan")

# Phase 1 box
rect(s4, 0.35, 1.5, 6.1, 5.45, fill=LIGHT_BLUE)
txbox(s4, "Phase 1 — Setup & Baseline Reproduction",
      0.5, 1.58, 5.8, 0.45, size=14, bold=True, color=DARK_BLUE)
bullet_block(s4, [
    "• Obtain data access",
    "•• Apply for dataset credentialing",
    "•• Preprocess patient cohort & features",
    "• Set up chosen baseline framework",
    "•• Install & configure AI Scientist pipeline",
    "• Reproduce published SOTA baseline",
    "•• Same feature set as SOTA paper",
    "•• Evaluate: AUROC, calibration, subgroups",
    "• Validate pipeline correctness",
    "•• Confirm results align with published numbers",
], 0.5, 2.1, 5.8, 4.7, size=14)

# Phase 2 box
rect(s4, 7.0, 1.5, 6.0, 5.45, fill=RGBColor(0xE8, 0xF5, 0xE9))
txbox(s4, "Phase 2 — Beat SOTA",
      7.15, 1.58, 5.7, 0.45, size=14, bold=True, color=RGBColor(0x1B, 0x5E, 0x20))
bullet_block(s4, [
    "• Define improvement targets",
    "•• AUROC, calibration slope, subgroups",
    "• Run AI Scientist pipeline",
    "•• Literature review on recent approaches",
    "•• Hypothesis generation & iteration",
    "•• Experimentation & evaluation",
    "• Cross-dataset validation",
    "•• Test generalisability on 2nd dataset",
    "• Compare two baseline frameworks",
    "•• Direct comparison as contribution",
], 7.15, 2.1, 5.7, 4.7, size=14)

# Arrow between phases
txbox(s4, "→", 6.2, 3.8, 0.7, 0.7, size=36, bold=True,
      color=MID_BLUE, align=PP_ALIGN.CENTER)


# ════════════════════════════════════════════════════════════════════════════
# Slide 5 — Open Questions
# ════════════════════════════════════════════════════════════════════════════
s5 = add_slide()
header_bar(s5, "Open Questions for Discussion")

# Q1 — Task
rect(s5, 0.35, 1.5, 3.9, 5.45, fill=RGBColor(0xFF, 0xF3, 0xCD))
txbox(s5, "1  Which Disease / Task?", 0.5, 1.58, 3.6, 0.45,
      size=14, bold=True, color=RGBColor(0x7B, 0x4F, 0x00))
bullet_block(s5, [
    "• What prediction problem",
    "• should we target first?",
    "• ",
    "• Criteria:",
    "•• Clear SOTA benchmark exists",
    "•• EHR-based (tabular)",
    "•• Clinically meaningful",
    "•• Feasible within Phase 1",
], 0.5, 2.1, 3.6, 4.7, size=13)

# Q2 — Dataset
rect(s5, 4.6, 1.5, 4.15, 5.45, fill=LIGHT_BLUE)
txbox(s5, "2  Which Dataset(s)?", 4.75, 1.58, 3.9, 0.45,
      size=14, bold=True, color=DARK_BLUE)
bullet_block(s5, [
    "Candidate public datasets:",
    "• MIMIC-IV  (PhysioNet)",
    "•• ~300k admissions, ICD codes,",
    "•• demographics, labs, medications",
    "•• Free with credentialing",
    "• eICU  (PhysioNet)",
    "•• ~200k ICU stays, 200+ hospitals",
    "•• Good for generalisability testing",
    "• NHANES  (US CDC)",
    "•• Population survey, fully open",
    "•• Chronic disease prediction",
], 4.75, 2.1, 3.9, 4.7, size=13)

# Q3 — Baseline
rect(s5, 9.1, 1.5, 3.9, 5.45, fill=RGBColor(0xE8, 0xF5, 0xE9))
txbox(s5, "3  Which Baseline Framework?", 9.25, 1.58, 3.6, 0.45,
      size=14, bold=True, color=RGBColor(0x1B, 0x5E, 0x20))
bullet_block(s5, [
    "Recommended:",
    "• Agent Laboratory",
    "•• Low complexity",
    "•• MIT license",
    "•• Human-in-the-loop",
    "• + AI-Researcher (Phase 2)",
    "•• NeurIPS 2025 Spotlight",
    "•• Math↔code rigor",
    "• ",
    "• Open to alternatives —",
    "• input welcome",
], 9.25, 2.1, 3.6, 4.7, size=13)


# ════════════════════════════════════════════════════════════════════════════
# Slide 6 — Next Steps
# ════════════════════════════════════════════════════════════════════════════
s6 = add_slide()
header_bar(s6, "Next Steps")

rect(s6, 0.35, 1.5, 12.63, 5.45, fill=LIGHT_GRAY)

steps = [
    ("Agree on target task & dataset",        "Today's meeting outcome"),
    ("Apply for dataset credentialing",        "PhysioNet registration if MIMIC-IV / eICU chosen"),
    ("Set up baseline framework",             "Agent Laboratory + dependencies"),
    ("Preprocess data & reproduce SOTA",      "Phase 1 — validate pipeline against published numbers"),
    ("Run AI Scientist pipeline",             "Phase 2 — hypothesis generation, experimentation, optimisation"),
    ("Cross-dataset evaluation",              "Test generalisability; compare two baseline frameworks"),
]

for i, (step, detail) in enumerate(steps):
    ty = 1.65 + i * 0.83
    # Number circle
    circ = rect(s6, 0.5, ty, 0.55, 0.55, fill=MID_BLUE)
    txbox(s6, str(i + 1), 0.5, ty + 0.04, 0.55, 0.45,
          size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)
    # Step title
    txbox(s6, step, 1.2, ty, 5.5, 0.35,
          size=15, bold=True, color=DARK_BLUE)
    # Detail
    txbox(s6, detail, 1.2, ty + 0.35, 11.0, 0.35,
          size=13, color=DARK_GRAY)


# ════════════════════════════════════════════════════════════════════════════
# Save
# ════════════════════════════════════════════════════════════════════════════
out = "C:/asi/research/medical_ai_scientist/presentation_medical_ai_scientist.pptx"
prs.save(out)
print(f"Saved: {out}")
