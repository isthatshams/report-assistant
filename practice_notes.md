# Practice run: Dec 24, 2026

8 questions chosen by Claude, run once through `answer.py` (top 5 chunks, `gpt-6-luna`).
Facts were looked up in the PDF text, not with the LLM. Page = PDF page number.
This is practice. It is not the 10-question test in Task 4.2.

| # | Question | Answer given | Fact in the PDF | Result |
|---|---|---|---|---|
| 1 | Total revenue in 2025? | Can't find | $3,349m (pages 2, 4, 16) | Wrong: missed |
| 2 | Total dividend per share for 2025? | 84 cents, page 20 | 84 cents, page 20 | Right |
| 3 | How many manufacturing plants? | 29, page 7 | 29, page 7 | Right |
| 4 | Who is the Chief Financial Officer? | Khalid Nabilsi, page 52 | Khalid Nabilsi, page 52 | Right |
| 5 | Who is the external auditor? | PwC, page 57 | PwC, page 57 | Right |
| 6 | When will Bedford start full commercial production? | Can't find | 2028, page 4 | Wrong: missed |
| 7 | Revenue in 2015? | Can't find | Not found in the report | Right refusal |
| 8 | Pfizer's revenue in 2025? | Can't find | Pfizer is not mentioned | Right refusal |

**Score: 6 of 8.** No invented answers.

## Why the 2 failures happened

Both are search failures. The LLM never received a passage with the answer.

- **Revenue:** pages 2 and 16 were in the top 5, but the wrong chunks of those pages.
  The first chunk with $3,349m was ranked 11th.
- **Bedford:** page 4 was not in the top 5.

Lesson: the right page in the top 5 is not enough. The right chunk must be there.
