from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from datetime import datetime

def generate_pdf(measurements, customer_name="Customer"):
    file_name = f"{customer_name}_measurements.pdf"
    c = canvas.Canvas(file_name, pagesize=A4)

    width, height = A4
    y = height - 50

    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, y, "AI BODY MEASUREMENT REPORT")
    y -= 30

    c.setFont("Helvetica", 11)
    c.drawString(50, y, f"Name: {customer_name}")
    y -= 20
    c.drawString(50, y, f"Date: {datetime.now().strftime('%d %b %Y')}")
    y -= 30

    c.setFont("Helvetica-Bold", 12)
    c.drawString(50, y, "Measurements (cm)")
    y -= 20

    c.setFont("Helvetica", 11)
    for key, value in measurements.items():
        label = key.replace("_", " ").title()
        note = ""

        if key in ["neck", "inseam"]:
            note = " (Estimated)"

        c.drawString(60, y, f"{label:<20}: {round(value,1)}{note}")
        y -= 18

    y -= 20
    c.setFont("Helvetica-Oblique", 9)
    c.drawString(
        50, y,
        "Note: Estimated measurements may require manual adjustment by tailor."
    )

    c.save()
    return file_name
