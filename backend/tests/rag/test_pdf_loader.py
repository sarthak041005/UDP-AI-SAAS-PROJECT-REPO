from app.rag.loaders.pdf_loader import PDFLoader

loader = PDFLoader(r"uploads\Week_5_Project (2).pdf")
docs = loader.load()

print(f"Loaded {len(docs)} pages")
print(docs[0].page_content[:500])