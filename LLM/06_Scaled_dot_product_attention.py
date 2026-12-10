import torch, math
import torch.nn.functional as F


def attention(q, k, v, causal=True):
    # q, k, v: (batch, heads, T , d_k)
    d_k = q.size(-1)
    scores = q @ k.transpose(-2, -1) / math.sqrt(d_k)  # (B,H,T,T)
    if causal:
        T = q.size(-2)
        mask = torch.tril(torch.ones(T, T, device=q.device)).bool()
        scores = scores.masked_fill(~mask, float("-inf"))

    weights = F.softmax(scores, dim=-1)
    return weights @ v, weights


B, H, T, d = 1, 1, 5, 8
q = k = v = torch.randn(B, H, T, d)
out, w = attention(q, k, v)
print(w[0, 0])  # lower-triangular matrix; each row sum to 1
