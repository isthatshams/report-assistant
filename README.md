# Report Assistant

Ask a question about a company's annual report and get an answer with the page number. If it can't find the answer, it says so.

Annual reports are long, and a wrong number matters. I built this to learn RAG and to get answers I can check, because each one shows its page number.

## Example

![One question answered with its page number, and one correctly refused](docs/screenshot.png)

## How it works

1. `ingest.py` reads the PDF, splits each page into 200-word chunks (40-word overlap), and stores their embeddings in Qdrant.
2. `search.py` finds the 15 chunks closest in meaning to the question.
3. `answer.py` sends them to an OpenAI model, which must answer only from those chunks and cite the page.

**Built with:** Python, pypdf, sentence-transformers, Qdrant, OpenAI API

## Run it

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

1. Create `.env` with `OPENAI_API_KEY=your-key`
2. Save the [Hikma 2025 annual report](https://www.hikma.com/media/wsnfgf3v/1-2025-annual-report.pdf) as `data/hikma_2025.pdf`
3. Run `python ingest.py`, then `python answer.py`

## Test results: 6/10

I tested 10 questions: 8 with answers in the report and 2 without. Some questions were drafted with AI help, and I checked the expected answers against the PDF. See
[results.md](results.md).

- 4 of 8 answerable questions passed.
- Both unanswerable questions were correctly refused.
- 3 failures came from search: the right passage was not in the top 15.
- 1 answer was incomplete.

Most failures came from search, not the LLM: the right passage ranked 22nd, 25th or 206th, so the model never saw it. It refused instead of inventing an answer. I learned to check what search returned before blaming the model.

## Known limits

- Vector search can miss a fact mentioned in one sentence of a long chunk.
- Page numbers are PDF page numbers, not the printed ones.
- A few chunks are longer than the embedding model's limit, so their ends are not searchable.

## Next step

Add keyword search alongside vector search, then test again with new questions.
