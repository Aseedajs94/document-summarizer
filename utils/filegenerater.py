from fpdf import FPDF

pdf = FPDF()
pdf.set_auto_page_break(auto=True, margin=15)
pdf.add_page()
pdf.set_font("Arial", "", 12)

text_block = "This is a sample paragraph of text to simulate a large document for testing summarization logic. " * 5

# Repeat enough lines to reach ~200 KB
for _ in range(1800):  # Adjust if needed for exact size
    pdf.multi_cell(0, 10, text_block)

pdf.output("sample_200kb_test.pdf")
