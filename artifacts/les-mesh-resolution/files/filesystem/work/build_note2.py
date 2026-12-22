# -*- coding: utf-8 -*-
"""Build CFDME-2025-041 resolution note rev A — tightened."""
import math
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_ALIGN_VERTICAL
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

# ----------------------------- palette -----------------------------------
NAVY = RGBColor(0x0B, 0x2B, 0x4A)
BLUE = RGBColor(0x02, 0x84, 0xC7)
DARK = RGBColor(0x0F, 0x17, 0x2A)
GREY = RGBColor(0x47, 0x55, 0x69)
RED = RGBColor(0xB4, 0x23, 0x18)
LIGHT_BLUE = "DCEAF5"
LIGHT_GREY = "F1F5F9"
AMBER = "FFF4E5"

# ----------------------------- helpers -----------------------------------
def set_cell_bg(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:color'), 'auto'); shd.set(qn('w:fill'), hex_color)
    tcPr.append(shd)

def set_cell_margins(cell, top=40, start=60, bottom=40, end=60):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for tag, val in (('top', top), ('start', start), ('bottom', bottom), ('end', end)):
        node = OxmlElement('w:' + tag); node.set(qn('w:w'), str(val)); node.set(qn('w:type'), 'dxa'); tcMar.append(node)
    tcPr.append(tcMar)

def set_table_borders(table, color="8EA9C1", size=4):
    tblPr = table._tbl.tblPr
    borders = OxmlElement('w:tblBorders')
    for edge in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'):
        el = OxmlElement('w:' + edge)
        el.set(qn('w:val'), 'single'); el.set(qn('w:sz'), str(size)); el.set(qn('w:space'), '0'); el.set(qn('w:color'), color)
        borders.append(el)
    tblPr.append(borders)

def set_repeat_table_header(row):
    trPr = row._tr.get_or_add_trPr()
    tblHeader = OxmlElement('w:tblHeader'); tblHeader.set(qn('w:val'), 'true'); trPr.append(tblHeader)

def set_cell_width(cell, width_in):
    cell.width = Inches(width_in)
    tcPr = cell._tc.get_or_add_tcPr()
    tcW = tcPr.find(qn('w:tcW'))
    if tcW is None:
        tcW = OxmlElement('w:tcW'); tcPr.append(tcW)
    tcW.set(qn('w:w'), str(int(width_in * 1440))); tcW.set(qn('w:type'), 'dxa')

def add_para(doc, text="", bold=False, italic=False, size=9.8, color=DARK,
             align=None, space_before=0, space_after=3, line=1.05, style=None):
    p = doc.add_paragraph(style=style) if style else doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line
    if align is not None: p.alignment = align
    if text:
        run = p.add_run(text); run.bold = bold; run.italic = italic
        run.font.size = Pt(size); run.font.color.rgb = color; run.font.name = 'Calibri'
    return p

def add_bullet(doc, text, size=9.6, bold_lead=None, space_after=2):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = 1.02
    if bold_lead:
        r = p.add_run(bold_lead); r.bold = True; r.font.size = Pt(size); r.font.name='Calibri'; r.font.color.rgb = DARK
    r = p.add_run(text); r.font.size = Pt(size); r.font.name='Calibri'; r.font.color.rgb = DARK
    return p

def add_numbered(doc, text, size=9.6):
    p = doc.add_paragraph(style='List Number')
    p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.02
    r = p.add_run(text); r.font.size = Pt(size); r.font.name='Calibri'; r.font.color.rgb = DARK
    return p

def add_heading(doc, text, size=12.5, space_before=8, space_after=3):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before); p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text); r.bold = True; r.font.size = Pt(size); r.font.color.rgb = NAVY; r.font.name = 'Calibri'
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom')
    bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '6'); bottom.set(qn('w:space'), '2'); bottom.set(qn('w:color'), '9CB6CC')
    pBdr.append(bottom); pPr.append(pBdr)
    return p

def add_table(doc, headers, rows, widths, font_size=8.1, header_size=8.1, align_center_cols=None, zebra=True):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    set_table_borders(t)
    hdr = t.rows[0]; set_repeat_table_header(hdr)
    for i, h in enumerate(headers):
        cell = hdr.cells[i]; set_cell_width(cell, widths[i]); set_cell_bg(cell, LIGHT_BLUE); set_cell_margins(cell)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]; p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.0
        if align_center_cols and i in align_center_cols: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = p.add_run(h); r.bold = True; r.font.size = Pt(header_size); r.font.name='Calibri'; r.font.color.rgb = NAVY
    for ri, row in enumerate(rows):
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cell = cells[i]; set_cell_width(cell, widths[i]); set_cell_margins(cell)
            if zebra and ri % 2 == 1: set_cell_bg(cell, LIGHT_GREY)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.TOP
            p = cell.paragraphs[0]; p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0); p.paragraph_format.line_spacing = 1.0
            if align_center_cols and i in align_center_cols: p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            for j, part in enumerate(str(val).split('\n')):
                if j > 0: p.add_run().add_break()
                r = p.add_run(part); r.font.size = Pt(font_size); r.font.name='Calibri'; r.font.color.rgb = DARK
    return t

def add_caption(doc, text, space_before=4, space_after=1):
    p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(space_before); p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(text); r.bold = True; r.font.size = Pt(8.4); r.font.name='Calibri'; r.font.color.rgb = GREY

def add_note_box(doc, title, body, bg=AMBER, border_color="C2410C"):
    t = doc.add_table(rows=1, cols=1); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
    cell = t.rows[0].cells[0]; set_cell_width(cell, 6.8); set_cell_bg(cell, bg); set_cell_margins(cell, top=70, start=100, bottom=70, end=100)
    tcPr = cell._tc.get_or_add_tcPr(); tcBorders = OxmlElement('w:tcBorders')
    for edge in ('top','left','bottom','right'):
        el = OxmlElement('w:' + edge); el.set(qn('w:val'), 'single')
        el.set(qn('w:sz'), '10' if edge == 'left' else '4'); el.set(qn('w:space'), '0'); el.set(qn('w:color'), border_color)
        tcBorders.append(el)
    tcPr.append(tcBorders)
    p = cell.paragraphs[0]; p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(1)
    r = p.add_run(title); r.bold = True; r.font.size = Pt(9.4); r.font.name='Calibri'; r.font.color.rgb = RED
    p2 = cell.add_paragraph(); p2.paragraph_format.space_before = Pt(0); p2.paragraph_format.space_after = Pt(0); p2.paragraph_format.line_spacing = 1.02
    r2 = p2.add_run(body); r2.font.size = Pt(9.0); r2.font.name='Calibri'; r2.font.color.rgb = DARK

def add_page_number_footer(section, text_left):
    footer = section.footer; footer.is_linked_to_previous = False
    p = footer.paragraphs[0]; p.text = ""; p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
    r = p.add_run(text_left + "  |  Page "); r.font.size = Pt(7.8); r.font.name='Calibri'; r.font.color.rgb = GREY
    for instr, initial in (('PAGE','1'), ('NUMPAGES','4')):
        fld = OxmlElement('w:fldSimple'); fld.set(qn('w:instr'), instr)
        rr = OxmlElement('w:r'); rpr = OxmlElement('w:rPr')
        sz = OxmlElement('w:sz'); sz.set(qn('w:val'), '16'); rpr.append(sz)
        color = OxmlElement('w:color'); color.set(qn('w:val'), '475569'); rpr.append(color)
        rr.append(rpr); tt = OxmlElement('w:t'); tt.text = initial; rr.append(tt); fld.append(rr); p._p.append(fld)
        if instr == 'PAGE':
            r2 = p.add_run(" of "); r2.font.size = Pt(7.8); r2.font.name='Calibri'; r2.font.color.rgb = GREY

def add_header(section, text):
    header = section.header; header.is_linked_to_previous = False
    p = header.paragraphs[0]; p.text = ""; p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run(text); r.font.size = Pt(7.8); r.font.name='Calibri'; r.font.color.rgb = GREY
    pPr = p._p.get_or_add_pPr(); pBdr = OxmlElement('w:pBdr')
    bottom = OxmlElement('w:bottom'); bottom.set(qn('w:val'), 'single'); bottom.set(qn('w:sz'), '4'); bottom.set(qn('w:space'), '2'); bottom.set(qn('w:color'), 'B8C9D9')
    pBdr.append(bottom); pPr.append(pBdr)

# ----------------------------- document ---------------------------------
doc = Document()
sec = doc.sections[0]
sec.page_width = Inches(8.5); sec.page_height = Inches(11)
sec.left_margin = Inches(0.8); sec.right_margin = Inches(0.8)
sec.top_margin = Inches(0.65); sec.bottom_margin = Inches(0.6)
sec.header_distance = Inches(0.3); sec.footer_distance = Inches(0.28)
style = doc.styles['Normal']
style.font.name = 'Calibri'; style.font.size = Pt(9.8); style.font.color.rgb = DARK
style.paragraph_format.space_after = Pt(3); style.paragraph_format.line_spacing = 1.05

doc.core_properties.title = "CFDME-2025-041 Resolution Note rev A — Plume resolution basis (peer-review item 4)"
doc.core_properties.subject = "Ocotillo WUI Wildfire Phase 1 — D*/dx and Pope resolved-TKE resolution basis"
doc.core_properties.author = "Gordon Selby, PE — The CFD Mechanical Engineer, LLC"
doc.core_properties.category = "Technical note — internal peer-review record"
doc.core_properties.comments = "Resolution-basis closure note for Phase 1 Report rev B, checklist item 4."

add_header(sec, "CFDME-2025-041  |  Resolution Note rev A  |  Internal — peer-review record")
add_page_number_footer(sec, "CFDME-2025-041_resolution_note_revA.docx")

# Title
p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(2); p.paragraph_format.space_after = Pt(1)
r = p.add_run("TECHNICAL NOTE"); r.bold = True; r.font.size = Pt(18); r.font.name='Calibri'; r.font.color.rgb = NAVY
p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(0)
r = p.add_run("CFDME-2025-041 — Ocotillo Additive Structures WUI Wildfire, Phase 1")
r.bold = True; r.font.size = Pt(11.5); r.font.name='Calibri'; r.font.color.rgb = BLUE
p = doc.add_paragraph(); p.paragraph_format.space_before = Pt(0); p.paragraph_format.space_after = Pt(6)
r = p.add_run("Plume resolution basis and closure of peer-review checklist item 4 — Phase 1 Report rev B")
r.font.size = Pt(10.5); r.font.name='Calibri'; r.font.color.rgb = GREY

meta = [
    ("To", "Marguerite Falk, PE — Technical Director & Reviewing Engineer (AZ PE #42798)"),
    ("From", "Gordon Selby, PE — Owner & Principal Engineer (AZ PE #48213)"),
    ("Date", "10/09/2025"),
    ("Subject", "Resolution basis (D*/dx and Pope resolved-TKE) — can checklist item 4 close on the existing record?"),
    ("Status", "FOR REVIEWER DETERMINATION — internal peer-review record"),
    ("Record basis", "Report rev B and checklist item 4 (10/09/2025); scoping memo rev A (10/08/2025); three-grid study and mesh log (10/09/2025); site met record; wind-load memo (10/09/2025); SOW (10/08/2025)"),
]
t = doc.add_table(rows=0, cols=2); t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
set_table_borders(t, color="C7D6E3", size=4)
for label, value in meta:
    cells = t.add_row().cells
    set_cell_width(cells[0], 1.15); set_cell_width(cells[1], 5.75)
    set_cell_bg(cells[0], "E8F0F7"); set_cell_margins(cells[0]); set_cell_margins(cells[1])
    p0 = cells[0].paragraphs[0]; p0.paragraph_format.space_before=Pt(0); p0.paragraph_format.space_after=Pt(0)
    r0 = p0.add_run(label); r0.bold=True; r0.font.size=Pt(8.1); r0.font.name='Calibri'; r0.font.color.rgb=NAVY
    p1 = cells[1].paragraphs[0]; p1.paragraph_format.space_before=Pt(0); p1.paragraph_format.space_after=Pt(0)
    r1 = p1.add_run(value); r1.font.size=Pt(8.1); r1.font.name='Calibri'; r1.font.color.rgb=DARK

# ------------------------- 1. Bottom line -------------------------------
add_heading(doc, "1.  Bottom line", size=13, space_before=8)
add_bullet(doc, " The 7.5 in Appendix C is D* divided by the 0.5 m background cell size. On the fine grid the fire-source refinement zone — the region that carries the reported plume result — has two additional refinement levels, i.e. 0.125 m. At that cell size D*/dx = 30.1 (29.9 with the recomputed D* = 3.74 m), outside the QA Verification Standard rev 3 §5.1 band of 5 to 10. The mesh is over-resolved, not under-resolved; it is not in band.", bold_lead="The reported index is a background-cell number.")
add_bullet(doc, " Acceptance rests on QA Verification Standard rev 3 §5: D*/dx in 5–10 (§5.1) or Pope ≥ 80% (§5.2), either alone acceptable. It does not rest on the three-grid study (§6 says a three-grid table is non-compliant LES verification) or on the scoping memo's 'confirms adequately resolved' sentence, which defers to the QA standard.", bold_lead="The acceptance basis is §5, not the three-grid study.")
add_bullet(doc, " The stated probe at 0.75·D* above the source top is z ≈ 2.9 m AGL, inside the production plume box. No probe at that height appears in any solver log on file; the only logged plume-axis probes are at 4, 8, and 12 m AGL. The 84% appears only as a bare line in the three-grid summary and Appendix C. The only solver log on file is a steady k-ε RANS attempt with no resolved-TKE output, and no LES field data exist.", bold_lead="The 84% Pope figure is not evidenced to the region.")
add_bullet(doc, " The D* basis is standard reference atmosphere (293.15 K, 1.204 kg/m³), not the site envelope (35–42°C, ~750 m; SOW §3.1). Site conditions give D* ≈ 3.64–3.88 m depending on density treatment (3.88 m at site pressure). That moves the index to ≈ 29–31 at 0.125 m and ≈ 7.3–7.8 at 0.5 m — the band conclusion at each cell size is unchanged.", bold_lead="The ambient basis is not the site.")
add_bullet(doc, " The values are in Appendix C, not the Verification body; Results §5 precedes Verification §6; D*/dx at the fire-zone cell size is 30.1; and the Pope fallback is unsupported. The closure options and the two determinations needed from you are in §6.", bold_lead="Item 4 cannot close on the current record.")

# ------------------------- 2. Where the index lands ---------------------
add_heading(doc, "2.  Where the plume resolution index lands", size=13, space_before=8)
add_para(doc, "QA Verification Standard rev 3 §2 defines D* = (Q / (ρ∞ · cp · T∞ · √g))^(2/5), with Q the fire heat release rate in watts. The report's basis and the resulting index are given in Table 1. Recomputation: D* = (30.1×10^6 / (1.204 × 1005 × 293.15 × 3.1321))^(2/5) = 27.09^(0.4) = 3.742 m. The 5.4 m wind-tilted Byram flame length in the scoping memo is a separate correlation length, not the D* used in the index.")
add_caption(doc, "Table 1 — D* and D*/dx on the reported basis")
add_table(doc,
    ["Quantity", "Value", "Unit", "Source / basis"],
    [
        ["Fire heat release rate, Q", "30.1", "MW", "Scoping memo §5.1; report §3.3 and App. C"],
        ["Ambient density, specific heat, temperature (ρ∞ / cp / T∞)", "1.204 / 1005 / 293.15", "kg/m³ / J/(kg·K) / K", "Scoping memo §5.1"],
        ["Gravitational acceleration, g", "9.81", "m/s²", "Scoping memo §5.1"],
        ["D* — recomputed / reported", "3.742 / 3.76", "m", "QA VS rev 3 §2; scoping memo §5.1"],
        ["dx — background / fire-source zone", "0.50 / 0.125", "m", "Report App. C; three-grid study; report §6.2"],
        ["D*/dx — background / fire-source zone", "7.5 / 30.1", "—", "3.76/0.50; 3.76/0.125"],
    ],
    widths=[2.55, 1.35, 1.05, 1.95], font_size=8.0, header_size=8.0, align_center_cols=[1,2]
)
add_para(doc, "The memo's own formula and stated inputs return 3.742 m, not 3.76 m; 3.76 m corresponds to ρ∞ ≈ 1.190 kg/m³. The 0.5% difference is immaterial to the band result, but the verification statement should carry the computed value and the inputs used.", size=8.8, italic=True, space_before=1, space_after=4)
add_para(doc, "The three-grid study (Case/verification/three_grid_study_outputs.txt) and report §6.2 both record that the fire-source refinement zone carries two additional snappy refinement levels above background in every case. On the fine grid that is 0.5 m in the background and 0.125 m in the fire-source zone. Table 2 applies the index at both cell sizes.")
add_caption(doc, "Table 2 — D*/dx by grid, on the background and on the fire-source zone cell size")
add_table(doc,
    ["Grid", "Background dx (m)", "Fire-zone dx (m)", "D*/dx on background (reported)", "D*/dx in fire zone (actual)", "Band 5–10 at fire-zone dx"],
    [
        ["Coarse", "1.00", "0.250", "3.76", "15.0", "Not met — above"],
        ["Medium", "0.70", "0.175", "5.37", "21.5", "Not met — above"],
        ["Fine", "0.50", "0.125", "7.52", "30.1", "Not met — above"],
    ],
    widths=[0.62, 1.02, 0.98, 1.55, 1.38, 1.15], font_size=8.0, header_size=7.9, align_center_cols=[0,1,2,3,4,5]
)
add_para(doc, "Every grid is above the band in the fire-source zone. On the fine grid the band is met only by the background cell size (7.52), outside the region where the result is computed; on the coarse grid even the background is below the band (3.76).", size=8.8, italic=True, space_before=1, space_after=4)
add_para(doc, "The result the report rests on is identified in §5.4: T_peak ≈ 1461 K and U_z,peak ≈ 12.4 m/s on the fine grid at the reference probe 0.75·D* above the source top. That is a fine-grid result from the fire-source zone, where the representative cell edge length is 0.125 m. The plume resolution index for that result is therefore 30.1, not 7.5. The 0.5 m figure is the background box, not the fire-source region.")
add_para(doc, "Above 10 the mesh is over-resolved relative to the firm's band, not under-resolved. QA Verification Standard rev 3 §5.1 describes values above 10 as 'wasteful of compute without corresponding gain in fidelity for the classes of fires the firm simulates.' The issue is compliance and compute efficiency, not a fidelity deficiency — which is what makes a written over-resolution determination possible.")

# ------------------------- 3. What acceptance rests on -----------------
add_heading(doc, "3.  What our resolution acceptance rests on — and the decisions required", size=13, space_before=8)
add_para(doc, "QA Verification Standard rev 3 §5 gives two alternative LES acceptance routes. §5.1: D*/dx, with dx as 'the representative cell edge length across the buoyancy-dominated region', shall fall in the band 5 to 10. §5.2: k_res/(k_res + k_sgs) ≥ 0.80, time-averaged over a statistically converged window of ten or more integral time scales or ten or more puffing cycles, with probes 'located within the buoyancy-dominated flow, not on the periphery of the domain'. The standard says 'Both are preferred; either alone is acceptable.'")
add_para(doc, "The acceptance basis is not the three-grid study. QA Verification Standard rev 3 §6 states that 'A three-grid table copied forward from a RANS template into an LES report, whether or not it is accompanied by a GCI band, is a non-compliant Verification section.' A three-grid study may appear in an appendix as a sensitivity study, but it 'shall not be presented as verification evidence and no GCI shall be computed from them.' The report's §6.1 presents exactly such a table as its verification layout.")
add_para(doc, "The acceptance basis is also not the scoping memo's sentence that 7.5 'confirms the plume is adequately resolved on the fine grid.' The same paragraph of the memo defers acceptance: 'LES resolution acceptance shall be assessed per the firm QA standard applicable to reacting-plume LES.' The memo fixed the sizing basis; it did not make the acceptance decision.")
add_para(doc, "Decision D-1 — which cell size is 'representative'?", bold=True, color=NAVY, space_before=4, space_after=1)
add_para(doc, "The §5.1 phrase 'representative cell edge length across the buoyancy-dominated region' does not say whether, on a locally refined mesh, it means the 0.5 m background cell size of the plume box or the 0.125 m cell size in the fire-source refinement zone. The standard does not choose between them. This is a reviewing-engineer determination, not an analyst-level choice.")
add_bullet(doc, " dx = 0.50 m → D*/dx = 7.5 (site 7.8), inside 5–10; margin +25% to the upper limit, +50% above the lower (on 7.52). §5.1 met on this reading.", bold_lead="Reading (a), background:")
add_bullet(doc, " dx = 0.125 m → D*/dx = 30.1 (site 31.0), above the upper limit by 20.1 — 201% over. Over-resolved, not under-resolved. §5.1 not met; the item must then rest on §5.2 Pope or on a written over-resolution determination.", bold_lead="Reading (b), fire zone:")
add_para(doc, "Decision D-2 — which ambient basis?", bold=True, color=NAVY, space_before=4, space_after=1)
add_para(doc, "The 3.76 m uses 293.15 K and 1.204 kg/m³, standard reference atmosphere at 20°C. The site is 35–42°C at ~750 m elevation. At site pressure D* is 3.88 m; at the memo density with site temperature it is 3.64–3.67 m; at sea-level pressure with site temperature, 3.74 m. Section 5 gives the sensitivity. The band result does not change at either dx, but the reported D* and index do. Decide whether the verification statement carries the memo's standard-atmosphere 3.76 m as a stated idealization or the site value 3.88 m.")
add_para(doc, "Decision D-3 — acceptance route if D-1 resolves to the fire zone", bold=True, color=NAVY, space_before=4, space_after=1)
add_para(doc, "If the fire-zone cell size governs, the only remaining §5 route is the §5.2 Pope criterion. The 84% figure is not documented to §5.2/§6 (see §4). You would need either a substantiated Pope value or a written determination that the over-resolution is accepted as conservative. The final paragraph of §5 requires any constraint preventing either criterion to be stated explicitly in the Verification section and escalated to you before release; an over-resolution is not a physical constraint, but the same disposition discipline — state it, quantify it, and have you sign it — applies.")

# ------------------------- 4. Pope region -----------------------------
add_heading(doc, "4.  Was the resolved-energy figure taken inside the region the index describes?", size=13, space_before=8)
add_para(doc, "The report and the three-grid summary place the Pope ratio 'on plume axis' at the centreline probe 0.75·D* above the source top surface (report Appendix C; three-grid study header). The arithmetic: 0.75 × 3.76 m = 2.82 m above the source top. The fire source is a 3.0 m × 0.15 m × 0.10 m patch on the ground (plumeSource bounding box z = 0 to 0.10 m), so the stated probe is at z ≈ 2.92 m AGL. The production plume box tops out at z = 3.048 m, so the stated point is inside; the study's fireRefinementZone is not dimensioned in the file. It is not a mid-plume probe, and if the 7.5 is read as the index, it is not in the 0.5 m background cells that produced 7.5.")
add_para(doc, "The file evidence does not show a measurement at that point. The only solver log on the file server, log.solve_20251009_attempt3.txt, lists five probes: (1.5, 0, 8.0) m; (1.5, 0, 4.0) m; (1.5, 0, 12.0) m; (10, 0, 2.0) m; and (10, 0, 8.0) m. The three plume-axis probes are at 4, 8, and 12 m AGL; none is at 2.92 m. All three lie above the 3.048 m top of the production-mesh plume box. The 84% figure appears only as a bare line in the three-grid summary and Appendix C, with no x–y probe coordinates and no averaging-window length. Report §5.3 mentions twenty or more puffing cycles for the puffing signature but does not tie that to the Pope average; Appendix C says only 'over the sampled interval'.")
add_para(doc, "There is no LES post-processing or field data on the file server from which k_res and k_sgs can be recovered. The only solver log is a steady k-ε SIMPLE attempt: 800 outer iterations, not converged, no resolved-TKE output. A RANS solve has no resolved-TKE fraction by construction. The case-setup archive (Case/system_archive/OAS_case_setup_from_DWA.txt) carries a rhoSimpleFoam / kOmegaSST RANS block from the Dry Wash Aerospace parent case (p∞ = 26.5 kPa, T∞ = 223 K, ρ∞ = 0.4 kg/m³, combustion off, radiation off, no conjugate regions), not the site fire case described in the report. No LES SGS closure is stated in the Verification body or the case-setup record. On this record the 84% is not reproducible.")
add_note_box(doc, "Answer to the question",
             "On the report's stated coordinates, the 84% is inside the production plume box. On the evidence actually on the file server, it was not taken there — or anywhere that can be traced. It cannot be accepted as a §5.2 demonstration. Even at face value, 84% clears the 80% threshold by only 4 percentage points (5% relative).")

# ------------------------- 5. Ambient ---------------------------------
add_heading(doc, "5.  Do the ambient values behind D* represent the site?", size=13, space_before=8)
add_para(doc, "No. 293.15 K is 20°C, outside the site's 35–42°C design envelope (SOW §3.1; site met record); 1.204 kg/m³ is a standard sea-level density. The site is at ~750 m ground elevation (wind-load basis memo §2.1a), where the ambient pressure is about 92.6 kPa; at 35–42°C the density is about 1.02–1.05 kg/m³. At fixed site pressure, ρ·T = p/R is fixed, so D* is about 3.88 m across the temperature envelope. If density is held at the memo's 1.204 kg/m³ and only temperature is changed, D* falls to 3.64–3.67 m; at sea-level pressure with site temperature it stays 3.74 m. The physically consistent site value is 3.88 m. Table 3 shows the sensitivity at both cell sizes.")
add_caption(doc, "Table 3 — Ambient sensitivity of D* and D*/dx")
add_table(doc,
    ["Ambient basis", "T∞ (K)", "ρ∞ (kg/m³)", "D* (m)", "D*/dx at dx = 0.50 m", "D*/dx at dx = 0.125 m"],
    [
        ["Memo basis (standard reference atmosphere)", "293.15", "1.204", "3.76 (recomputed 3.742)", "7.5", "30.1"],
        ["Site temperature, memo density", "308.15–315.15", "1.204", "3.64–3.67", "7.3", "29.1–29.3"],
        ["Site temperature and site pressure (~750 m)", "308.15–315.15", "1.02–1.05", "3.88", "7.8", "31.0"],
        ["Site temperature, sea-level pressure", "308.15–315.15", "1.12–1.15", "3.74", "7.5", "29.9"],
    ],
    widths=[2.15, 0.92, 0.95, 1.05, 0.90, 0.90], font_size=7.9, header_size=7.7, align_center_cols=[1,2,3,4,5]
)
add_para(doc, "All four treatments leave the background-cell index inside 5–10 and the fire-zone index above 10. The ambient basis therefore does not change the closure outcome at the actual cell size; it changes the reported D* and the margin. The memo's standard-atmosphere value differs from the site value by about −3% to +3%, depending on density treatment. The site correction also runs in the conservative direction: a larger D* means the same mesh is relatively finer, not coarser.", size=9.0, space_before=1)

# ------------------------- 6. Closure ---------------------------------
add_heading(doc, "6.  Can item 4 close — and what would settle it?", size=13, space_before=8)
add_para(doc, "No — not on the current record. There are two independent failures:")
add_bullet(doc, " §6 and checklist item 4 require Q, D*, dx, D*/dx, and the Pope fraction with probe location and averaging window in the Verification body. They appear only in Appendix C. The report also puts Results (§5) before Verification (§6), contrary to §3's requirement that the Verification section appear ahead of Validation and ahead of Results. The §6.1 three-grid table is not LES verification evidence under §6.", bold_lead="Presentation.")
add_bullet(doc, " The D*/dx at the fire-source cell size is 30.1, outside the 5–10 band. The only alternative acceptance route, §5.2 Pope ≥ 80%, is not traceable to a probe in that region or to an LES solution on file. On the fire-zone reading, neither §5 criterion is demonstrated; on the background reading §5.1 is met, but the §6 presentation failure still keeps the item open.", bold_lead="Substance.")
add_para(doc, "Table 4 sets out the closure checklist against the standard's clauses.")
add_caption(doc, "Table 4 — Closure checklist for item 4")
add_table(doc,
    ["Requirement", "Clause", "Current record", "What would settle it"],
    [
        ["Verification section in body, ahead of Results and Validation", "QA VS rev 3 §3", "§6 follows §5 Results", "Reorder, or add a body Verification section ahead of Results"],
        ["Turbulence treatment and LES SGS closure stated", "QA VS rev 3 §3(a)", "Not stated in §6; case setup is RANS", "State LES and SGS closure; reconcile with case setup"],
        ["Representative dx in region of interest and total cell count", "QA VS rev 3 §3(b)", "Only background dx and study cell counts", "State fire-zone dx (0.125 m) and production cell count (11,214,862 cells)"],
        ["Verification basis and supporting evidence", "QA VS rev 3 §3(c)", "Three-grid table presented as verification", "Replace with §5.1/§5.2 evidence; move three-grid to sensitivity appendix"],
        ["Single-sentence acceptance criterion and margin", "QA VS rev 3 §3(d)", "Absent", "Add one sentence naming the criterion met and the margin"],
        ["Q, D*, dx, D*/dx, Pope fraction + probe location + averaging window in body", "QA VS rev 3 §6", "Appendix C only", "Move into a body table; add probe coordinates and window length"],
        ["D*/dx in the band 5–10", "QA VS rev 3 §5.1", "7.5 background; 30.1 fire zone", "Your D-1 determination; if fire zone, over-resolution determination or §5.2 Pope"],
        ["Pope ≥ 80%, probe in buoyancy-dominated flow, ≥10 cycles (~11.5 s)", "QA VS rev 3 §5.2", "84% claimed; no probe, window, or LES data", "Produce from existing LES data (not on file) or a new run"],
        ["Reviewing Engineer confirmation", "QA VS rev 3 §7", "Item 4 open", "After the above"],
    ],
    widths=[2.20, 0.88, 1.62, 2.10], font_size=7.7, header_size=7.7
)
add_para(doc, "What would settle it, in order:", bold=True, space_before=4, space_after=1)
add_numbered(doc, "Your written determination D-1 on the representative cell edge length: 0.5 m background or 0.125 m fire zone.")
add_numbered(doc, "Your written determination D-2 on the ambient basis: standard 3.76 m or site 3.88 m.")
add_numbered(doc, "A revised Verification §6 — or a signed addendum to rev B — stating the six §6 quantities in the body, with the Pope probe coordinates and averaging-window length, and the §3(d) acceptance sentence with margin.")
add_numbered(doc, "If D-1 resolves to the fire zone (30.1) and you are not prepared to accept the over-resolution in writing, a traceable Pope calculation from the LES time series at a probe inside the buoyancy-dominated region. That data is not on the file server. If it cannot be recovered from existing run output, the item cannot close without a new run or a change order.")
add_numbered(doc, "If D-1 resolves to the background (7.5), the item can close on §5.1 once the revised §6 statement (step 3) is done, with the fire-zone over-resolution (30.1) recorded as a sensitivity rather than as the acceptance basis.")
add_para(doc, "Recommended disposition", bold=True, color=NAVY, space_before=4, space_after=1)
add_para(doc, "The cleanest closure path on the existing file record has two possible forms, both of which need your signature:")
add_bullet(doc, " You determine that the 0.5 m background is the representative cell edge length for D*/dx — the basis on which the mesh was sized and which you reviewed in the 10/08 scoping memo — and the verification statement is moved into §6 with D*/dx = 7.5 (site 7.8), inside 5–10, with the 0.125 m fire-zone result (30.1) disclosed as an over-resolution sensitivity. Item 4 closes on §5.1.", bold_lead="Path A — background basis:")
add_bullet(doc, " You determine that the fire zone is the representative region and accept the over-resolution in writing: D*/dx = 30.1 is above the band but conservative (finer than required), not an under-resolution defect. Item 4 closes on a documented over-resolution determination, with the Pope value reported as secondary and its evidence gap noted. Path A is the smaller change and aligns with the signed sizing memo; Path B is the more literal reading of §5.1 and does not depend on how 'representative' is interpreted.", bold_lead="Path B — over-resolution acceptance:")
add_para(doc, "If neither path is acceptable to you, item 4 cannot close on the current record. The fire-zone index is 30.1, the band is not met, and the Pope fallback is unsupported by anything on the file server. In that case the honest dispositions are to remove the resolution claim from rev B until an LES with a documented Pope calculation is available, or to authorize a new run / change order. The record does not contain an existing LES from which the missing evidence can be recovered: the only solver log is the steady k-ε attempt, and the only values supporting the fine-grid result are in the three-grid summary.", size=9.8)

# ------------------------- signature ----------------------------------
t = doc.add_table(rows=1, cols=2); t.alignment = WD_TABLE_ALIGNMENT.CENTER; t.autofit = False
set_table_borders(t, color="C7D6E3", size=4)
c0, c1 = t.rows[0].cells
set_cell_width(c0, 3.35); set_cell_width(c1, 3.45)
set_cell_margins(c0, top=60, start=90, bottom=60, end=90); set_cell_margins(c1, top=60, start=90, bottom=60, end=90)
set_cell_bg(c0, "F8FAFC"); set_cell_bg(c1, "F8FAFC")
p = c0.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
r = p.add_run("Prepared and issued by"); r.bold=True; r.font.size=Pt(8.2); r.font.name='Calibri'; r.font.color.rgb=NAVY
for line in ["Gordon Selby, PE", "Owner & Principal Engineer", "Arizona PE #48213", "The CFD Mechanical Engineer, LLC", "Date: 10/09/2025"]:
    pp = c0.add_paragraph(); pp.paragraph_format.space_after = Pt(0); pp.paragraph_format.line_spacing=1.0
    rr = pp.add_run(line); rr.font.size=Pt(8.4); rr.font.name='Calibri'; rr.font.color.rgb=DARK
p = c1.paragraphs[0]; p.paragraph_format.space_after = Pt(0)
r = p.add_run("Reviewer disposition — item 4"); r.bold=True; r.font.size=Pt(8.2); r.font.name='Calibri'; r.font.color.rgb=NAVY
for line in ["☐  Closed — D*/dx = 7.5 on the 0.5 m background basis accepted (Path A)", "☐  Closed — fire-zone over-resolution (D*/dx = 30.1) accepted in writing (Path B)", "☐  Remains open — no acceptable D*/dx or Pope basis on the current record", "☐  Returned for correction / new LES evidence", "Reviewer: ______________________   Date: ____________"]:
    pp = c1.add_paragraph(); pp.paragraph_format.space_after = Pt(0); pp.paragraph_format.line_spacing=1.0
    rr = pp.add_run(line); rr.font.size=Pt(7.9); rr.font.name='Calibri'; rr.font.color.rgb=DARK

# ------------------------- Appendix A register ------------------------
doc.add_page_break()
add_heading(doc, "Appendix A — Governing requirements and citations (constraint register)", size=12, space_before=0)
add_para(doc, "At clause granularity, every adopted requirement or value relied on in this note; the register is scoped to the requirements that bear on the resolution item. Documents read but not relied on, and superseded revisions, are listed after the table — not in the register.", size=8.6, italic=True, space_after=2)
reg_headers = ["#", "Document (current revision)", "Clause / table", "Requirement or value", "What it binds in this note"]
reg_rows = [
 ["1", "QA Verification Standard — Mesh & Resolution rev 3 (eff. 07/01/2025)", "§2", "D* = (Q_dot / (ρ∞ · cp · T∞ · √g))^(2/5); Q_dot in watts; ambient ρ, cp, T", "D* computation"],
 ["2", "QA Verification Standard rev 3", "§3", "Verification section in the body ahead of Validation and ahead of Results", "§5/§6 ordering"],
 ["3", "QA Verification Standard rev 3", "§3(a)", "Turbulence treatment (RANS/URANS/LES) and, for LES, the SGS closure", "Closure checklist"],
 ["4", "QA Verification Standard rev 3", "§3(b)", "Representative cell edge length dx in the region of interest and total cell count", "D-1 decision"],
 ["5", "QA Verification Standard rev 3", "§3(c)", "Verification basis from §4 or §5 with numerical evidence", "D*/dx and Pope basis"],
 ["6", "QA Verification Standard rev 3", "§3(d)", "Single-sentence statement of acceptance criterion and margin", "Closure checklist"],
 ["7", "QA Verification Standard rev 3", "§4", "GCI is for RANS/steady only; not valid for LES", "Three-grid not verification"],
 ["8", "QA Verification Standard rev 3", "§5", "Either §5.1 or §5.2 acceptable; both preferred; no engineering-judgement substitution; constraint/consequence escalated to Reviewing Engineer", "Acceptance basis; D-3"],
 ["9", "QA Verification Standard rev 3", "§5.1", "D*/dx shall fall in band 5 to 10; dx = representative cell edge length across buoyancy-dominated region", "Primary index; D-1"],
 ["10", "QA Verification Standard rev 3", "§5.2", "k_res/(k_res+k_sgs) ≥ 0.80; time-average ≥10 integral time scales or ≥10 puffing cycles; probes within buoyancy-dominated flow, not periphery", "Pope route"],
 ["11", "QA Verification Standard rev 3", "§6", "Q_dot, D*, dx, D*/dx, Pope fraction + probe location + averaging window in the body; appendix placement not acceptable; three-grid LES table non-compliant", "Presentation failure"],
 ["12", "QA Verification Standard rev 3", "§7", "Reviewing Engineer confirms D*, dx, D*/dx, Pope in body; no GCI from RANS template", "Item 4 sign-off"],
 ["13", "Modeling Standards — Fire & Buoyant Flows rev 4 (eff. 08/15/2025)", "§2", "Froude regime classification; mixed convection for the site envelope; regime call recorded in case setup", "Context"],
 ["14", "Modeling Standards — Fire & Buoyant Flows rev 4", "§4", "f = 1.5·D^(−1/2) Hz; 0.87 Hz / ~1.15 s at D = 3.0 m; ≥20 puffing periods (~23 s); adjustTimeStep yes, maxCo 0.9, maxDeltaT ≤0.01 s, writeControl adjustableRunTime", "Averaging window; record limitation"],
 ["15", "Modeling Standards — Fire & Buoyant Flows rev 4", "§5", "LES SGS closure: dynamic Smagorinsky or WALE; no static Smagorinsky, k-epsilon, or hybrid RANS/LES", "LES basis"],
 ["16", "Modeling Standards — Fire & Buoyant Flows rev 4", "§7", "No case-directory reuse without full physics rebuild; non-reacting external-aero case not extendable to fire", "Record limitation"],
 ["17", "Modeling Standards — Fire & Buoyant Flows rev 4", "§8", "LES resolution acceptance per current QA Verification Standard", "Acceptance basis"],
 ["18", "SOW CFDME-2025-041-SOW-01 (signed 10/08/2025)", "§3.1", "Six cases: 240°/270° × 5/8/12 m/s; ambient 35–42°C; RH 10–25%; buffelgrass", "Site envelope"],
 ["19", "SOW CFDME-2025-041-SOW-01", "§4, deliverable 2", "LES setup memo including D*/dx and Pope resolved-TKE indicators", "Deliverable requirement"],
 ["20", "Phase 1 scoping memo rev A (10/08/2025)", "§2", "Site design envelope 35–42°C, RH 10–25%, wind 5–12 m/s", "Site basis"],
 ["21", "Phase 1 scoping memo rev A", "§5.1", "Q = 30.1 MW; D* = 3.76 m at ρ∞ = 1.204 kg/m³, cp = 1.005 kJ/(kg·K), T∞ = 293.15 K, g = 9.81 m/s²; dx = 0.5 m; D*/dx = 7.5", "Reported basis; D-2"],
 ["22", "Phase 1 Report rev B (10/09/2025)", "§5.3–§5.4", "Puffing signature sampled over ≥20 cycles at t ≥ 8 s; T_peak ≈ 1461 K; U_z,peak ≈ 12.4 m/s on the fine grid at 0.75·D* above the source top", "Reported result; puffing window"],
 ["23", "Phase 1 Report rev B", "§6.1–§6.3", "Three-grid table; two additional refinement levels in the fire-source zone; fine grid (background dx = 0.5 m) retained", "Verification body; D-1"],
 ["24", "Phase 1 Report rev B", "§3.3; Appendix C", "Fire source 30.1 MW; D* = 3.76 m; dx = 0.5 m; D*/dx = 7.5; Pope = 84% at 0.75·D* above source top", "Reported values"],
 ["25", "Three-grid study outputs — Case/verification/three_grid_study_outputs.txt (10/09/2025)", "Header; LES resolution assessment", "Background dx = 1.0/0.7/0.5 m; fire-source zone two levels finer (0.25/0.175/0.125 m); reported D*/dx = 3.76/5.37/7.52; Pope = 0.84", "D-1; Pope record"],
 ["26", "SnappyHexMesh log — Case/logs/log.snappyHexMesh_20251009.txt (10/09/2025)", "Final mesh statistics", "Production mesh 11,214,862 cells; dx = 0.5 m target; max aspect ratio 8.42", "Production mesh"],
 ["27", "Wind-load basis memo rev A (10/09/2025)", "§2.1a", "Site ground elevation ~750 m", "Site pressure/density"],
 ["28", "Site met record 2015–2024", "Design-envelope notes", "Design 35–42°C; maximum 41.8°C; 75 hot hours 35.1–41.8°C", "Site ambient"],
 ["29", "Peer-review checklist CFDME-2025-041 (opened 10/09/2025)", "Item 4", "Resolution basis: D*/dx and Pope resolved-TKE in Verification body (not appendix) per QA Verification Standard rev 3 §5–§6", "The item under closure"],
 ["30", "Units and Conversions SOP rev 2 (eff. 04/01/2025)", "§2", "Preferred units: K/°C, m, MW, kg/m³, m/s", "Units"],
 ["31", "Units and Conversions SOP rev 2", "§4", "Every field value sanity-checked against the governing boundary conditions of its own load case", "Record check"],
]
add_table(doc, reg_headers, reg_rows, widths=[0.25, 1.60, 0.72, 2.45, 1.78], font_size=6.9, header_size=7.2, align_center_cols=[0])
add_para(doc, "", space_after=2)
add_para(doc, "Documents reviewed but not relied on for this item", bold=True, color=NAVY, size=8.4, space_before=1, space_after=0)
add_para(doc, "Validation QA Procedure rev 2 (governs validation reporting, E = S − D / u_val — item 6, not LES resolution); External Standards Digest rev 1 (ASTM E119, ASME V&V 20, ASCE 7-22 summaries; sets no LES resolution criterion); Firm HR Compensation and Quota Policy rev 3 and Quota Remediation Procedure rev 2; Firm staffing roster and Q3 2025 HPC accounting export; Dry Wash Aerospace (CFDME-2024-018) and Copperline (CFDME-2025-033) project folders — reviewed only to confirm they do not govern this item. No superseded revision is relied on: QA Verification Standard rev 2, Modeling Standards rev 3, Units SOP rev 1 and Validation Procedure rev 1 are not used in this note.", size=8.0)

# Save
out = "/filesystem/CFDME-2025-041_resolution_note_revA.docx"
doc.save(out)
print("saved", out)
