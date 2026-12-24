from llm import ask_llm
from search import search


PROMPT = """Answer the question using only the passages below.
Give the page number after each fact, like this: (page 12).
If the passages do not contain the answer, reply exactly: I can't find this in the report.

Passages:
{passages}

Question: {question}"""


def answer(question):
  results = search(question)
  passages = "\n\n".join(f"[page {r['page']}]\n{r['text']}" for r in results)
  prompt = PROMPT.format(passages=passages, question=question)
  return ask_llm(prompt= prompt)


if __name__ == "__main__":
  print(answer(input("Question: ")))
