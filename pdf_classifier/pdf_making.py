from reportlab.pdfgen import canvas
import os

# Folders
os.makedirs("pdfs/Resume", exist_ok=True)
os.makedirs("pdfs/Invoice", exist_ok=True)
os.makedirs("pdfs/ResearchPaper", exist_ok=True)

# Resume PDFs
for i in range(1, 11):
    pdf = canvas.Canvas(f"pdfs/Resume/resume_{i}.pdf")
    pdf.drawString(100, 800, f"Resume {i}")
    pdf.drawString(100, 780, f"Name: Candidate {i}")
    pdf.drawString(100, 760, "Education: B.Tech Computer Science")
    pdf.drawString(100, 740, "Skills: Python, SQL, Machine Learning")
    pdf.drawString(100, 720, "Projects: Customer Churn Prediction")
    pdf.save()

# Invoice PDFs
for i in range(1, 11):
    pdf = canvas.Canvas(f"pdfs/Invoice/invoice_{i}.pdf")
    pdf.drawString(100, 800, "INVOICE")
    pdf.drawString(100, 780, f"Invoice Number: INV{i:03d}")
    pdf.drawString(100, 760, f"Customer: Company {i}")
    pdf.drawString(100, 740, f"Amount: Rs.{i*5000}")
    pdf.drawString(100, 720, "GST: 18%")
    pdf.save()

# Research PDFs
for i in range(1, 11):
    pdf = canvas.Canvas(f"pdfs/ResearchPaper/paper_{i}.pdf")
    pdf.drawString(100, 800, f"Research Paper {i}")
    pdf.drawString(100, 780, "Abstract: This paper discusses modern techniques.")
    pdf.drawString(100, 760, "Introduction: Research in this field is growing rapidly.")
    pdf.drawString(100, 740, "Methodology: Various ML algorithms were evaluated.")
    pdf.drawString(100, 720, "Results: Experimental results show good performance.")
    pdf.drawString(100, 700, "Conclusion: The proposed method is effective.")
    pdf.drawString(100, 680, "References: Research Articles")
    pdf.save()

print("30 PDFs generated successfully!")