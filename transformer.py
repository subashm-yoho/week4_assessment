from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

Path("results").mkdir(exist_ok=True)
rng = np.random.default_rng(0)
X = rng.random((4, 8)) 

def softmax(s):
    e = np.exp(s - s.max(axis=-1, keepdims=True))
    return e / e.sum(axis=-1, keepdims=True)


def head(x, d):
    Wq, Wk, Wv = (rng.standard_normal((x.shape[1], d)) for _ in range(3))
    Q, K, V = x @ Wq, x @ Wk, x @ Wv
    weights = softmax(Q @ K.T / np.sqrt(d))
    return weights @ V, weights


output, weights = head(X, 8)
print("Single-head attention weights (4x4):\n", weights.round(3))
print("Row sums:", weights.sum(axis=1))
assert np.allclose(weights.sum(axis=1), 1.0)
print("Attention weights (4x4): each row sums to 1.0")
print("Output:\n", output.round(3))

heads = [head(X, 4)[0] for _ in range(2)]
concat = np.concatenate(heads, axis=1)
projected = concat @ rng.standard_normal((8, 8))
print("\n2 heads -> concat:", concat.shape, "projected:", projected.shape)
print(projected.round(3))


def positional_encoding(positions, d):
    pos = np.arange(positions)[:, None]
    div = 10000 ** (np.arange(0, d, 2) / d)
    pe = np.zeros((positions, d))
    pe[:, 0::2] = np.sin(pos / div)
    pe[:, 1::2] = np.cos(pos / div)
    return pe


plt.imshow(positional_encoding(10, 8), aspect="auto", cmap="coolwarm")
plt.colorbar()
plt.xlabel("Dimension")
plt.ylabel("Position")
plt.title("Sinusoidal positional encoding")
plt.savefig("results/positional_encoding.png", dpi=150)

from transformers import pipeline, set_seed  
set_seed(42)
fill = pipeline("fill-mask", model="bert-base-uncased")
print("\nBERT fill-mask:")
for r in fill("The customer cannot [MASK] to the account.")[:3]:
    print(f"  {r['token_str']}  {r['score']:.3f}")
gen = pipeline("text-generation", model="gpt2")
print("\nGPT-2:", gen("Customer support is important because",
                     max_new_tokens=30, do_sample=True)[0]["generated_text"])

NOTES = """1. Encoder-only (BERT) reads left and right context together.
2. It suits understanding tasks: classification, NER, fill-mask.
3. Decoder-only (GPT-2) sees only earlier tokens (causal mask).
4. It suits generation, predicting one token at a time.
5. RNNs process words one by one and forget long-range information.
6. Transformers use attention to link any two words and train in parallel."""
Path("results/task3_notes.md").write_text(NOTES, encoding="utf-8")
print("\n" + NOTES)
