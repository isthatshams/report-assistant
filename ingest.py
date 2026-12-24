from pypdf import PdfReader
from qdrant_client import QdrantClient
from qdrant_client.models import Distance,PointStruct,VectorParams
from sentence_transformers import SentenceTransformer

PDF_PATH = "data/hikma_2025.pdf"
CHUNK_SIZE = 200
OVERLAP = 40
MODEL_NAME = "all-mpnet-base-v2"
DB_PATH = "qdrant_data"
COLLECTION = "reports"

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


def save_chunks(chunks):
  model =SentenceTransformer(MODEL_NAME)
  vectors = model.encode([c["text"] for c in chunks], show_progress_bar=True)

  client =QdrantClient(path=DB_PATH)
  if client.collection_exists(COLLECTION):
    client.delete_collection(COLLECTION)
  client.create_collection(COLLECTION,
                            vectors_config=VectorParams(size=vectors.shape[1], distance=Distance.COSINE))
  points =[
    PointStruct(id=i, vector = vector.tolist(), payload = chunk)
    for i, (vector, chunk) in enumerate(zip(vectors, chunks))
  ]
  client.upsert(COLLECTION, points = points)
  count = client.count(COLLECTION).count
  client.close()
  return count


if __name__ == "__main__":
  pages = read_pages(PDF_PATH)
  chunks = make_chunks(pages, "Hikma Annual Report 2025")
  print("Pages: ", len(pages))
  print("Chunks: ", len(chunks))
  print("Stored:", save_chunks(chunks))
