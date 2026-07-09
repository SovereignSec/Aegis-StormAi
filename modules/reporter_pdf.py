from fpdf import FPDF
import json
import os

def run(target):
    if not os.path.exists("results.json"):
        return "[-] Error: No data found in results.json!"

    # تحميل البيانات
    with open("results.json", "r") as f:
        data = json.load(f)

    if target not in data:
        return f"[-] No results found for target: {target}"

    # إنشاء ملف الـ PDF
    pdf = FPDF()
    pdf.add_page()
    
    # عنوان التقرير
    pdf.set_font("Arial", 'B', 20)
    pdf.cell(200, 10, txt="Aegis-Storm Security Report", ln=True, align='C')
    pdf.set_font("Arial", 'I', 12)
    pdf.cell(200, 10, txt=f"Target: {target} | Coded by Elite Wolf 🐺", ln=True, align='C')
    pdf.ln(10)
    
    # محتوى التقرير
    pdf.set_font("Arial", size=12)
    for module, content in data[target].items():
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(200, 10, txt=f"--- {module.upper()} RESULTS ---", ln=True)
        pdf.set_font("Arial", size=10)
        pdf.multi_cell(0, 7, txt=str(content))
        pdf.ln(5)
    
    # حفظ الملف
    output_file = f"Report_{target}.pdf"
    pdf.output(output_file)
    return f"[+] PDF Report generated successfully: {output_file}"
