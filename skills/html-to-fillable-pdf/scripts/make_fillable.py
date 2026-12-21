"""Build a fillable (AcroForm) PDF from a compact JSON spec.

Usage: python3 make_fillable.py spec.json output.pdf
"""
import json
import sys

from reportlab.lib.colors import HexColor, black, white
from reportlab.lib.pagesizes import A4, LETTER
from reportlab.pdfgen import canvas

M = 50          # side margin
BOTTOM = 60     # keep clear of footer
SECTION_BG = HexColor("#DDDDDD")


def build(spec, out):
    W, H = A4 if spec.get("page", "A4").upper() == "A4" else LETTER
    c = canvas.Canvas(out, pagesize=(W, H))
    c.setTitle(spec.get("title", "Form"))
    c.setAuthor(spec.get("author", ""))
    form = c.acroForm
    state = {"y": H - 50}

    def ensure(h):
        if state["y"] - h < BOTTOM:
            c.showPage()
            state["y"] = H - 50

    def label(text, x, top):
        c.setFont("Helvetica", 8)
        c.setFillColor(HexColor("#444444"))
        c.drawString(x, top - 9, text)
        c.setFillColor(black)

    def text_field(f, x, top, w):
        """Single-line text or date field. Returns height used."""
        label(f["label"], x, top)
        form.textfield(name=f["name"], tooltip=f["label"], x=x, y=top - 34,
                       width=w, height=20, borderStyle="underlined",
                       borderWidth=0.8, borderColor=black, textColor=black,
                       fontName="Helvetica", fontSize=10, forceBorder=True)
        return 60

    def multiline_field(f, x, top, w):
        h = f.get("height", 90)
        label(f["label"], x, top)
        form.textfield(name=f["name"], tooltip=f["label"], x=x,
                       y=top - 14 - h, width=w, height=h,
                       fieldFlags="multiline", borderStyle="solid",
                       borderWidth=0.8, borderColor=black, textColor=black,
                       fontName="Helvetica", fontSize=10, forceBorder=True)
        return h + 30

    def select_field(f, x, top, w):
        """reportlab 5.0.x cannot build dropdowns reliably, so a select is a
        text field whose label lists the allowed options."""
        opts = f.get("options", [])
        g = dict(f)
        if opts:
            g["label"] = f"{f['label']} ({' / '.join(opts)})"
        return text_field(g, x, top, w)

    def checkbox_row(f, top):
        x = M
        c.setFont("Helvetica", 10)
        c.setFillColor(black)
        for opt in f["options"]:
            name = f"{f['name']}_{opt.lower().replace(' ', '_')}"
            step = c.stringWidth(opt, "Helvetica", 10) + 48
            if x + step > W - M:
                x = M
                top -= 24
            form.checkbox(name=name, tooltip=opt, x=x, y=top - 14, size=12,
                          borderStyle="solid", borderWidth=1,
                          borderColor=black, fillColor=white,
                          textColor=black, buttonStyle="check")
            c.drawString(x + 17, top - 11, opt)
            x += step
        return top - 24 - 6

    def section_header(title):
        ensure(60)
        y = state["y"]
        c.setFillColor(SECTION_BG)
        c.setStrokeColor(black)
        c.rect(M, y - 16, W - 2 * M, 18, fill=1, stroke=1)
        c.setFillColor(black)
        c.setFont("Helvetica-Bold", 10)
        c.drawString(M + 6, y - 11, title.upper())
        state["y"] = y - 30

    def draw_single(f):
        full_w = W - 2 * M
        t = f.get("type", "text")
        if t == "multiline":
            h = f.get("height", 90) + 30
            ensure(h)
            state["y"] -= multiline_field(f, M, state["y"], full_w)
        elif t == "select":
            ensure(60)
            state["y"] -= select_field(f, M, state["y"], full_w)
        else:
            ensure(60)
            state["y"] -= text_field(f, M, state["y"], full_w)

    def draw_pair(a, b):
        ensure(60)
        half = (W - 2 * M) / 2 - 10
        xs = [M, M + (W - 2 * M) / 2 + 10]
        for x, f in zip(xs, (a, b)):
            if f.get("type") == "select":
                select_field(f, x, state["y"], half)
            else:
                text_field(f, x, state["y"], half)
        state["y"] -= 60

    # Title block
    c.setFont("Helvetica-Bold", 16)
    c.drawCentredString(W / 2, state["y"], spec.get("title", "Form"))
    if spec.get("subtitle"):
        c.setFont("Helvetica", 8)
        c.drawCentredString(W / 2, state["y"] - 14, spec["subtitle"])
    state["y"] -= 44

    for sec in spec["sections"]:
        section_header(sec["title"])
        fields = sec["fields"]
        i = 0
        while i < len(fields):
            f = fields[i]
            nxt = fields[i + 1] if i + 1 < len(fields) else None
            if f.get("type") == "checkbox_group":
                ensure(40)
                state["y"] = checkbox_row(f, state["y"])
                i += 1
            elif (f.get("width") == "half" and nxt is not None
                  and nxt.get("width") == "half"
                  and nxt.get("type") not in ("checkbox_group", "multiline")
                  and f.get("type") != "multiline"):
                draw_pair(f, nxt)
                i += 2
            else:
                draw_single(f)
                i += 1
        state["y"] -= 8

    if spec.get("footer"):
        c.setFont("Helvetica", 8)
        c.setFillColor(HexColor("#555555"))
        c.drawCentredString(W / 2, 40, spec["footer"])

    c.showPage()
    c.save()


if __name__ == "__main__":
    with open(sys.argv[1], encoding="utf-8") as fh:
        build(json.load(fh), sys.argv[2])
    print("written", sys.argv[2])
