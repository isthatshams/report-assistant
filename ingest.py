from pypdf import PdfReader

PDF_PATH = "data/hikma_2025.pdf"


def read_pages(path):
  reader = PdfReader(path)
  pages = []
  for number,page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    pages.append({"page":number, "text": text})
  return pages



if __name__ == "__main__":
  pages = read_pages(PDF_PATH)
  print("Total Pages = ", len(pages))
  for number in [4, 57, 104]:
    print(f"\n--- PDF Page {number} ---")
    print(pages[number - 1]["text"][:500])
