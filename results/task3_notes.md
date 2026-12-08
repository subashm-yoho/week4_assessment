1. Encoder-only (BERT) reads left and right context together.
2. It suits understanding tasks: classification, NER, fill-mask.
3. Decoder-only (GPT-2) sees only earlier tokens (causal mask).
4. It suits generation, predicting one token at a time.
5. RNNs process words one by one and forget long-range information.
6. Transformers use attention to link any two words and train in parallel.