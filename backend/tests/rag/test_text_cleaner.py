from app.rag.loaders.pdf_loader import PDFLoader
from app.rag.preprocess.text_cleaner import TextCleaner

# Load PDF
loader = PDFLoader(r"uploads\Week_5_Project (2).pdf")
docs = loader.load()

# Clean text
cleaner = TextCleaner()

for doc in docs:
    doc.page_content = cleaner.clean(doc.page_content)

print("=" * 50)
print("FIRST 1000 CHARACTERS AFTER CLEANING")
print("=" * 50)
print(docs[0].page_content[:1000])