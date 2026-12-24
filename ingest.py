from pypdf import PdfReader

PDF_PATH = "data/hikma_2025.pdf"
CHUNK_SIZE = 200
OVERLAP = 40

def read_pages(path):
  reader = PdfReader(path)
  pages = []
  for number,page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    pages.append({"page":number, "text": text})
  return pages


def make_chunks(pages, source):
  chunks = []
  step =CHUNK_SIZE - OVERLAP
  for page in pages:
    words = page["text"].split()
    for start in range(0, len(words), step):
      text = " ".join(words[start: start + CHUNK_SIZE])
      chunks.append({"text": text, "page": page["page"], "source": source})
      if start + CHUNK_SIZE >= len(words):
        break
  return chunks


if __name__ == "__main__":
  pages = read_pages(PDF_PATH)
  chunks = make_chunks(pages, "Hikma Annual Report 2025")
  print("Pages: ", len(pages))
  print("Chunks: ", len(chunks))
  for chunk in chunks[10:12]:
    print(f"\n--- PDF page {chunk['page']} ---")
    print(chunk["text"])
