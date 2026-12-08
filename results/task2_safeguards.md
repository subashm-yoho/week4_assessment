Model: gemini-3.5-flash-lite

# 5 safeguards
1. Ground factual answers in company documents and show the source.
2. Allow 'I don't know' and hand over to a human when unsure.
3. Do calculations in code, not in the LLM.
4. Validate structured output with a schema and retry on failure.
5. Log answers and review high-risk ones with a human.
