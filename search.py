from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer

from ingest import COLLECTION, DB_PATH, MODEL_NAME

model = SentenceTransformer(MODEL_NAME)

def search(question, limit=15):
  vector = model.encode(question).tolist()
  client = QdrantClient(path = DB_PATH)
  hits = client.query_points(COLLECTION, query=vector, limit=limit).points
  client.close()
  return [
    {"score": hit.score,"page":hit.payload["page"], "text": hit.payload["text"]} for hit in hits
  ]



if __name__ == "__main__":
  question = input("Question: ")
  for result in search(question):
    print(f"\n--- page {result['page']} | score {result['score']:.2f} ---")
    print(result["text"][:300])
