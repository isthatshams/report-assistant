import json

from answer import answer

with open("questions.json") as file:
  questions = json.load(file)


with open("results.md","w") as file:
  file.write("# Test results\n\n")
  for number, item in enumerate(questions,start=1):
    print(f"Running {number}/{len(questions)}")
    reply = answer(item["question"])
    file.write(f"## {number}. {item['question']}\n\n")
    file.write(f"- Expected: {item['answer']} (page {item['page']})\n")
    file.write(f"- Got: {reply}\n")
    file.write("- Result: \n\n")
