from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
import os

def create_presentation(name, client, deadline, value, summary, source_email):
    prs = Presentation()
    prs.slide_width  = Inches(13.33)
    prs.slide_height = Inches(7.5)

    DARK_BG   = RGBColor(0x1E, 0x1E, 0x2E)
    ACCENT    = RGBColor(0x61, 0xAF, 0xEF)
    WHITE     = RGBColor(0xFF, 0xFF, 0xFF)
    SUBTEXT   = RGBColor(0xAB, 0xB2, 0xBF)

    def set_bg(slide):
        fill = slide.background.fill
        fill.solid()
        fill.fore_color.rgb = DARK_BG

    def add_textbox(slide, text, x, y, w, h, size, color, bold=False):
        txBox = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
        tf = txBox.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        p.text = text
        p.runs[0].font.size  = Pt(size)
        p.runs[0].font.color.rgb = color
        p.runs[0].font.bold  = bold
        return txBox

    # --- Slide 1: Title ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_textbox(slide, "Bid Opportunity Brief", 0.5, 0.8, 12, 1.2, 40, ACCENT,    bold=True)
    add_textbox(slide, name,                    0.5, 2.0, 12, 1.0, 28, WHITE,     bold=True)
    add_textbox(slide, f"Client: {client}",     0.5, 3.2, 12, 0.6, 20, SUBTEXT)
    add_textbox(slide, f"Source: {source_email}",0.5, 3.9, 12, 0.6, 16, SUBTEXT)

    # --- Slide 2: Summary ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_textbox(slide, "Opportunity Summary",   0.5, 0.5, 12, 0.8, 28, ACCENT, bold=True)
    add_textbox(slide, summary,                 0.5, 1.6, 12, 4.0, 20, WHITE)

    # --- Slide 3: Key Details ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_textbox(slide, "Key Details",           0.5, 0.5, 12, 0.8, 28, ACCENT, bold=True)
    add_textbox(slide, "Contract Value",        0.5, 1.6, 5,  0.5, 16, SUBTEXT)
    add_textbox(slide, f"${value:,.0f}",        0.5, 2.1, 5,  0.7, 32, WHITE,  bold=True)
    add_textbox(slide, "Submission Deadline",   7.0, 1.6, 5,  0.5, 16, SUBTEXT)
    add_textbox(slide, str(deadline),           7.0, 2.1, 5,  0.7, 32, WHITE,  bold=True)

    # --- Slide 4: Next Steps ---
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_bg(slide)
    add_textbox(slide, "Recommended Next Steps", 0.5, 0.5, 12, 0.8, 28, ACCENT, bold=True)
    steps = "1.  Review full RFP document\n2.  Assess internal capability & capacity\n3.  Assign bid team lead\n4.  Prepare cost estimate\n5.  Submit proposal before deadline"
    add_textbox(slide, steps, 0.5, 1.6, 12, 4.5, 20, WHITE)

    # Save to desktop
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    path = os.path.join(desktop, f"{name.replace(' ', '_')}_brief.pptx")
    prs.save(path)
    return {"status": "created", "path": path}