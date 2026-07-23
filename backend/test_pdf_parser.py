from backend.app.rag.loaders.pdf_parser import extract_text_from_pdf

pdf_path = "sample.pdf"

text = extract_text_from_pdf(pdf_path)

print(text)
