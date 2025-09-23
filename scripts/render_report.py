#!/usr/bin/env python3
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from reportlab.lib import colors
from pathlib import Path
import json, datetime

def draw_section(c, title, kvs, y):
    c.setFont("Helvetica-Bold", 14); c.setFillColor(colors.black)
    c.drawString(2*cm, y, title); y -= 0.7*cm
    c.setFont("Helvetica", 11)
    for k,v in kvs:
        c.drawString(2*cm, y, f"{k}: {v}"); y -= 0.6*cm
    return y-0.3*cm

def main():
    repo = Path(".")
    out_pdf = repo / "reports" / "VERSEC_Run_Report.pdf"
    out_pdf.parent.mkdir(parents=True, exist_ok=True)
    summary = {}
    S = repo/"reports"/"summary.json"
    if S.exists():
        data = json.loads(S.read_text())
        for k,v in data.items(): summary[k]=v
    c = canvas.Canvas(str(out_pdf), pagesize=A4)
    y = 27*cm
    c.setFont("Helvetica-Bold", 18)
    c.drawString(2*cm, y, "VERSEC v2.0 — Run Summary"); y -= 1.2*cm
    c.setFont("Helvetica", 10); c.setFillColor(colors.gray)
    c.drawString(2*cm, y, f"Generated: {datetime.datetime.utcnow().isoformat()}Z"); y -= 1.0*cm
    for name in sorted(summary.keys()):
        y = draw_section(c, name, [(name, round(float(summary[name]),3))], y)
        if y < 5*cm: c.showPage(); y = 27*cm
    c.setFont("Helvetica-Oblique", 9); c.setFillColor(colors.gray)
    c.drawString(2*cm, 2*cm, "Note: Functional evidence only; not proof of phenomenology. Interpret with VERSEC decision rubric.")
    c.save(); print(f"Wrote {out_pdf}")

if __name__ == "__main__": main()
