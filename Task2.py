import pandas as pd
from fpdf import FPDF

# ========== STEP 1: Read Data ==========
try:
    data = pd.read_csv("marks.csv")
except FileNotFoundError:
    print("❌ Error: 'marks.csv' not found. Please make sure the file exists.")
    exit()

# ========== STEP 2: Analyze Data ==========
average_marks = data["Marks"].mean()
topper = data.loc[data["Marks"].idxmax()]
lowest = data.loc[data["Marks"].idxmin()]
subject_groups = data.groupby("Subject")["Marks"].mean()

# ========== STEP 3: Generate PDF Report ==========
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", "B", 16)
pdf.set_text_color(0, 102, 204)
pdf.cell(200, 10, txt="Student Marks Report", ln=True, align='C')
pdf.ln(10)

# Summary Section
pdf.set_font("Arial", size=12)
pdf.set_text_color(0)
pdf.cell(200, 10, txt=f"Total Students: {len(data)}", ln=True)
pdf.cell(200, 10, txt=f"Average Marks: {average_marks:.2f}", ln=True)
pdf.cell(200, 10, txt=f"Topper: {topper['Name']} ({topper['Subject']} - {topper['Marks']} marks)", ln=True)
pdf.cell(200, 10, txt=f"Lowest Scorer: {lowest['Name']} ({lowest['Subject']} - {lowest['Marks']} marks)", ln=True)
pdf.ln(5)

# Subject-wise Average
pdf.set_font("Arial", "B", 12)
pdf.cell(200, 10, txt="Subject-wise Average Marks:", ln=True)
pdf.set_font("Arial", size=12)
for subject, avg in subject_groups.items():
    pdf.cell(200, 10, txt=f"{subject}: {avg:.2f}", ln=True)

pdf.ln(10)

# Table Header
pdf.set_font("Arial", "B", 12)
pdf.set_fill_color(220, 220, 220)
pdf.cell(60, 10, "Name", 1, 0, 'C', True)
pdf.cell(60, 10, "Subject", 1, 0, 'C', True)
pdf.cell(60, 10, "Marks", 1, 1, 'C', True)

# Table Rows
pdf.set_font("Arial", size=12)
for _, row in data.iterrows():
    pdf.cell(60, 10, row["Name"], 1)
    pdf.cell(60, 10, row["Subject"], 1)
    pdf.cell(60, 10, str(row["Marks"]), 1, ln=True)

# Save PDF
pdf.output("report.pdf")
print("✅ Report generated successfully: report.pdf")