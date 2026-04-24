from reportlab.platypus import SimpleDocTemplate, Table, Paragraph, TableStyle, Spacer
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from datetime import datetime


def create_receipt(receipt_data, output_filename="receipt.pdf"):
    pdf = SimpleDocTemplate(
        output_filename,
        pagesize=A4,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )

    styles = getSampleStyleSheet()
    title_style = styles["Heading1"]
    title_style.alignment = 1

    normal_style = styles["Normal"]
    normal_style.alignment = 1

    title = Paragraph("Payment Receipt", title_style)
    receipt_number = Paragraph(f"Receipt #: {receipt_data.get('receipt_number', 'N/A')}", normal_style)
    date_para = Paragraph(f"Date: {receipt_data.get('date', datetime.now().strftime('%d/%m/%Y'))}", normal_style)
    customer_para = Paragraph(f"Customer: {receipt_data.get('customer_name', 'N/A')}", normal_style)

    spacer = Spacer(1, 0.3 * inch)

    table_data = [
        ["Date", "Description", "Duration", "Amount (Rs.)"]
    ]

    for item in receipt_data.get("items", []):
        table_data.append([
            item.get("date", ""),
            item.get("description", ""),
            item.get("duration", ""),
            item.get("amount", "")
        ])

    table_data.append(["", "", "Sub Total", receipt_data.get("subtotal", "0.00/-")])
    table_data.append(["", "", "Discount", receipt_data.get("discount", "0.00/-")])
    table_data.append(["", "", "Total", receipt_data.get("total", "0.00/-")])

    style = TableStyle([
        ("BOX", (0, 0), (-1, -1), 1, colors.black),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2C3E50")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("BACKGROUND", (0, 1), (-1, -2), colors.HexColor("#ECF0F1")),
        ("BACKGROUND", (0, -2), (-1, -1), colors.HexColor("#D5DBDB")),
        ("FONTNAME", (0, -2), (-1, -1), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, 0), 11),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
        ("TOPPADDING", (0, 0), (-1, 0), 12),
    ])

    table = Table(table_data, colWidths=[1.5 * inch, 3 * inch, 1.5 * inch, 1.5 * inch])
    table.setStyle(style)

    pdf.build([title, receipt_number, date_para, customer_para, spacer, table])


if __name__ == "__main__":
    sample_data = {
        "receipt_number": "RCP-2026-001",
        "date": "18/04/2026",
        "customer_name": "John Doe",
        "items": [
            {
                "date": "16/11/2020",
                "description": "Full Stack Development with React & Node JS - Live",
                "duration": "Lifetime",
                "amount": "10,999.00/-"
            },
            {
                "date": "16/11/2020",
                "description": "Geeks Classes: Live Session",
                "duration": "6 months",
                "amount": "9,999.00/-"
            }
        ],
        "subtotal": "20,998.00/-",
        "discount": "-3,000.00/-",
        "total": "17,998.00/-"
    }

    create_receipt(sample_data, "receipt.pdf")
    print("Receipt generated successfully: receipt.pdf")