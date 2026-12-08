# Week 4 Assessment - LLM Fundamentals
Run: `pip install -r requirements.txt`, add `.env`, then run task1 to task4.
Outputs are saved in `results/`.

Decisions
- Gemini API for Tasks 2 and 4; model set by GEMINI_MODEL.
- Replies are cached in `.cache.json` (delete it for fresh runs).
- tiktoken is an OpenAI tokenizer, so counts for other models are estimates.
- Ticket score counts category and priority both correct.
