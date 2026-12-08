from pathlib import Path
import tiktoken

MODELS = [
    ("GPT (GPT-6 Luna)", "OpenAI", "Closed", "1.05M", "Cheap, high-volume tasks",
     "https://developers.openai.com/api/docs/models"),
    ("Claude (Haiku 5.5)", "Anthropic", "Closed", "1M", "Fast classification, extraction",
     "https://platform.claude.com/docs/en/models/haiku-5-5/overview"),
    ("Llama (4 Scout)", "Meta", "Open weights", "10M", "Self-hosting, long documents",
     "https://developer.meta.com/ai/models/llama-4/"),
    ("Gemini (3.8 Flash)", "Google", "Closed", "1M", "Multimodal, long context",
     "https://ai.google.dev/gemini-api/docs/models"),
]

PRICES = {"GPT-6 Luna": (0.10, 0.50), "Claude Haiku 5.5": (0.10, 0.50),
          "Gemini 3.8 Flash": (0.75, 3.75)}

page = ("Large language models read text as tokens. A token can be a word, "
        "part of a word or punctuation. Cost and context limits use tokens. ") * 18
TEXTS = {
    "sentence": "The customer cannot log in to the account.",
    "paragraph": "Our team builds support tools. Customers raise tickets about billing, "
                 "login and app errors. We want a model that sorts them quickly and "
                 "tells us which ones are urgent.",
    "page": page,
    "json": '{"name": "Ravi", "skills": ["Python", "SQL"], "years_experience": 3}',
    "tamil": "எனக்கு இன்று என் கணக்கில் உள்நுழைய முடியவில்லை.",
}


def estimate_cost(input_tokens, output_tokens, price_in, price_out):
    """USD cost; prices are per 1M tokens."""
    return (input_tokens * price_in + output_tokens * price_out) / 1_000_000


enc = tiktoken.get_encoding("o200k_base")
out = ["# Task 1", "", "## Model comparison",
       "| Family | Owner | Weights | Context | Strengths | Source |", "|---|---|---|---|---|---|"]
out += ["| " + " | ".join(m) + " |" for m in MODELS]

out += ["", "## Tokens (tiktoken o200k_base)",
        "| Text | Words | Tokens | Words/token | Fits 8k | Fits 128k |", "|---|---|---|---|---|---|"]
extra = {"long_doc (extra demo)": page * 40}
for name, text in {**TEXTS, **extra}.items():
    words, tokens = len(text.split()), len(enc.encode(text))
    fit = ["Yes" if tokens <= limit else "No" for limit in (8_000, 128_000)]
    out.append(f"| {name} | {words} | {tokens} | {words / tokens:.2f} | {fit[0]} | {fit[1]} |")

chats = 1000 * 30
out += ["", "## Monthly cost (1000 chats/day, 30 days, 1500 in + 400 out)",
        "| Model | $/month |", "|---|---|"]
for name, (p_in, p_out) in PRICES.items():
    out.append(f"| {name} | {estimate_cost(1500 * chats, 400 * chats, p_in, p_out):.2f} |")

out += ["", "## Recommendation",
        "1. Public support bot: Claude Haiku 5.5 (GPT-6 Luna costs the same).",
        "2. Reason: low cost, fast, large context; test both on real tickets first.",
        "3. Private on-premise tool: Llama 4 Scout.",
        "4. Reason: open weights run on our servers, so data stays inside.",
        "5. Trade-off: we need strong GPUs, maintenance and a licence check."]
report = "\n".join(out)
Path("results").mkdir(exist_ok=True)
Path("results/task1.md").write_text(report, encoding="utf-8")
print("Saved results/task1.md")
for line in out:
    print(line.encode("ascii", "replace").decode())
