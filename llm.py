from dotenv import load_dotenv
from openai import OpenAI, APIConnectionError, AuthenticationError, RateLimitError

load_dotenv()
MODEL = "gpt-6-luna"

def ask_llm(prompt):
  client = OpenAI()
  try:
    response =client.responses.create(model=MODEL, input=prompt)
    return response.output_text
  except AuthenticationError:
    raise SystemExit("Wrong API Key. check OPENAI_API_KEY in .env.")
  except APIConnectionError:
    raise SystemExit("Could not reach OpenAI. Check your internet.")
  except RateLimitError:
    raise SystemExit("Rate limit reached or no API credit. Check your billing page.")


if __name__ == "__main__":
  print(ask_llm("In one Sentence, what is an annual report?"))
