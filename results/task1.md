# Task 1

## Model comparison
| Family | Owner | Weights | Context | Strengths | Source |
|---|---|---|---|---|---|
| GPT (GPT-6 Luna) | OpenAI | Closed | 1.05M | Cheap, high-volume tasks | https://developers.openai.com/api/docs/models |
| Claude (Haiku 5.5) | Anthropic | Closed | 1M | Fast classification, extraction | https://platform.claude.com/docs/en/models/haiku-5-5/overview |
| Llama (4 Scout) | Meta | Open weights | 10M | Self-hosting, long documents | https://developer.meta.com/ai/models/llama-4/ |
| Gemini (3.8 Flash) | Google | Closed | 1M | Multimodal, long context | https://ai.google.dev/gemini-api/docs/models |

## Tokens (tiktoken o200k_base)
| Text | Words | Tokens | Words/token | Fits 8k | Fits 128k |
|---|---|---|---|---|---|
| sentence | 8 | 9 | 0.89 | Yes | Yes |
| paragraph | 29 | 33 | 0.88 | Yes | Yes |
| page | 450 | 523 | 0.86 | Yes | Yes |
| json | 7 | 24 | 0.29 | Yes | Yes |
| tamil | 6 | 16 | 0.38 | Yes | Yes |
| long_doc (extra demo) | 18000 | 20881 | 0.86 | No | Yes |

## Monthly cost (1000 chats/day, 30 days, 1500 in + 400 out)
| Model | $/month |
|---|---|
| GPT-6 Luna | 10.50 |
| Claude Haiku 5.5 | 10.50 |
| Gemini 3.8 Flash | 78.75 |

## Recommendation
1. Public support bot: Claude Haiku 5.5 (GPT-6 Luna costs the same).
2. Reason: low cost, fast, large context; test both on real tickets first.
3. Private on-premise tool: Llama 4 Scout.
4. Reason: open weights run on our servers, so data stays inside.
5. Trade-off: we need strong GPUs, maintenance and a licence check.