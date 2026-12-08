# Week 4 Assessment - LLM Fundamentals
Run: `pip install -r requirements.txt`, add `.env`, then run task1 to task4.
Outputs are saved in `results/`.

Decisions
- Gemini API for Tasks 2 and 4; model set by GEMINI_MODEL.
- Replies are cached in `.cache.json` (delete it for fresh runs).
- tiktoken is an OpenAI tokenizer, so counts for other models are estimates.
- Ticket score counts category and priority both correct.

## Task 4 observations (gemini-3.5-flash-lite)
- Classification (category+priority): v1 14/15, v2 13/15, v3 14/15. Category was 15/15 in all. Extra prompt detail did not improve results here; a one-ticket gap is too small to rank them.
- Chain-of-thought: 5/5 with and without. The problems may be too easy to show a difference.
- Temperature: 0 gave 1/5 unique; 0.7 and 1.2 gave 2/5 each.
- Top-p: 0.3 gave 3/5 unique, 0.95 gave 2/5. This is not the expected trend; 5 runs is too few to conclude.
- Structured output: plain 5/5 invalid JSON, JSON mode 0/5 invalid. One valid output still differed from the expected answer.