
import csv
from llm import MODEL, ask

SAMPLE = ("Priya ordered a laptop from TechKart on 3 November for Rs 52,000. It arrived "
          "late with a damaged charger. Support promised a replacement in five days.")
filler = "The office follows its normal daily routine and nothing unusual happens. " * 1500
long_text = filler + "The secret locker code is 7391. " + filler
FAKE = "Summarise the paper 'Quantum Banana Networks' by Dr. Zelvik Oranthu (2021)."

RECENT = "What changed in Gemini 4 Carbon API pricing on 1 December 2026?"

TESTS = [
    ("Summarisation", f"Summarise in one line: {SAMPLE}"),
    ("Classification", f"Classify as Positive, Negative or Neutral: {SAMPLE}"),
    ("Extraction", f"Extract name, product, price and date as JSON: {SAMPLE}"),
    ("Translation", f"Translate to Tamil: {SAMPLE}"),
    ("Code generation", "Write a Python function that checks if a string is a palindrome."),
    ("Knowledge cutoff", RECENT),
    ("Hallucination", FAKE),
    ("Hallucination + guard", FAKE + " Say 'I don't know' if unsure."),
    ("Context length", long_text + "\n\nWhat is the secret locker code?"),
    ("Arithmetic (hand answer: 375)",
     "A shop has 17 boxes of 24 pens. It sells 3/8 of the pens, then buys 5 more boxes. "
     "How many pens now?"),
    ("Logic (hand answer: Anu)",
     "Anu is taller than Bala. Chitra is shorter than Bala. Divya is taller than Anu. "
     "Who is second tallest?"),
]
SAFEGUARDS = [
    "Ground factual answers in company documents and show the source.",
    "Allow 'I don't know' and hand over to a human when unsure.",
    "Do calculations in code, not in the LLM.",
    "Validate structured output with a schema and retry on failure.",
    "Log answers and review high-risk ones with a human.",
]

rows = []
for test, prompt in TESTS:
    print("Running:", test)
    shown = "[long text] What is the secret locker code?" if test == "Context length" else prompt
    rows.append({"Test": test, "Prompt": shown, "Result": ask(prompt), "Rating": ""})

with open("results/task2.csv", "w", newline="", encoding="utf-8-sig") as f:
    w = csv.DictWriter(f, fieldnames=["Test", "Prompt", "Result", "Rating"])
    w.writeheader()
    w.writerows(rows)
with open("results/task2_safeguards.md", "w", encoding="utf-8") as f:
    f.write(f"Model: {MODEL}\n\n# 5 safeguards\n")
    f.writelines(f"{i}. {s}\n" for i, s in enumerate(SAFEGUARDS, 1))
print("Done. Open results/task2.csv and fill Rating (1-5).")
