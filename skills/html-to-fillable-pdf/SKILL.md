---
name: "html-to-fillable-pdf"
description: Create fillable PDF forms (real AcroForm fields that work in PDF readers and browsers) from a short JSON spec, with an optional HTML preview. Use whenever the user asks for a fillable PDF, a PDF form, a form that can be filled in and printed or saved as PDF, a printable form with text boxes or check boxes, or wants a form that looks like a paper PDF but works on screen. Also use when the user asks to turn a form design into a PDF, or wants low token use for building forms.
metadata:
  version: "1.0.0"
---

# HTML-to-Fillable-PDF

Build fillable PDF forms with a small JSON spec and one Python script.

## Why a spec, not full HTML

Fillable fields only exist in the PDF file format (AcroForm). HTML-to-PDF converters
(browser print, WeasyPrint, wkhtmltopdf) make a static PDF with no fields. So the
fields must be written into the PDF directly. The JSON spec is the source of truth:
it is short, easy to edit, and costs fewer tokens than HTML plus CSS plus a conversion step.

Use an HTML preview only when the user wants to see the layout in a browser first.
The preview is optional. Do not convert it to PDF to get fields.

## Workflow

1. **Collect the fields.** Ask one short question if the field list is missing.
   Use the field types below. Keep labels short.
2. **Write the spec** as JSON, following `assets/example-spec.json`.
3. **Build the PDF:**
   ```bash
   python3 scripts/make_fillable.py spec.json /mnt/user-data/outputs/<name>.pdf
   ```
   Requires `reportlab` (`pip install reportlab --break-system-packages`).
4. **Verify the fields:**
   ```bash
   python3 -c "from pypdf import PdfReader; print(list(PdfReader('/mnt/user-data/outputs/<name>.pdf').get_fields().keys()))"
   ```
   Every field name in the spec must appear in the list.
5. **Present the file** with `present_files`. Give a short summary and the field count.
   Do not repeat the spec in the reply.

## Spec format

```json
{
  "title": "Form title",
  "subtitle": "Optional line under the title",
  "footer": "Optional footer text",
  "page": "A4",
  "sections": [
    {
      "title": "1. Section name",
      "fields": [
        {"name": "full_name", "label": "Full name", "type": "text", "width": "half"},
        {"name": "notes", "label": "Notes", "type": "multiline", "height": 90},
        {"name": "items", "type": "checkbox_group", "options": ["Repair", "Other"]},
        {"name": "priority", "label": "Priority", "type": "select", "options": ["Low", "High"], "width": "half"}
      ]
    }
  ]
}
```

- `name`: unique, letters, digits and underscores only. It is the field key in the PDF.
- `type`: `text` (default), `multiline`, `checkbox_group`, `select`.
- `width`: `half` puts two consecutive half fields side by side. Otherwise the field is full width.
- `select` is a text field. The label lists the allowed values, because the
  dropdown builder in reportlab 5.0.x fails. Do not promise a real dropdown.
- Dates: use `text` with a label such as "Date (DD/MM/YYYY)". Date pickers are not supported.
- Page sizes: `A4` (default) or `LETTER`.

## Rules

- Do not use HTML `<form>` or JavaScript in the PDF. PDF readers do not run them.
- Keep field names unique across the whole form. Duplicate names share one value.
- After building, always run step 4 to confirm the fields exist.
- Do not claim a field works in a specific browser unless it was tested there.
  Say the file opens in PDF readers. Browsers that show PDF fields can also fill them,
  but a browser may not keep the typed values unless the user saves or prints the file.
- Checkbox names are generated as `<group>_<option>` in lowercase with underscores.
- For a static PDF with no fields, any HTML-to-PDF tool is fine.

## Files

- `scripts/make_fillable.py`: builds the PDF from the spec.
- `assets/example-spec.json`: a small working example covering every field type.
