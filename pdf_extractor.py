import pdfplumber

PDF_PATH = "../data/raw_pdf/question_bank.pdf"
OUTPUT_PATH = "../data/extracted_text/questions.txt"

text = ""

with pdfplumber.open(PDF_PATH) as pdf:
    for page in pdf.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
    f.write(text)

print("✅ PDF text extracted successfully")
