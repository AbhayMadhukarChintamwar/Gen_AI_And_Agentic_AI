import torch


def rope_freqs(head_dim, max_len, theta=10000.0):
    inv = 1.0 / (theta ** (torch.arange(0, head_dim, 2).float() / head_dim))
    t = torch.arange(max_len).float()
    freqs = torch.outer(t, inv)  # (max_len, head_dim/2)
    return torch.cos(freqs), torch.sin(freqs)


def apply_rope(x, cos, sin):
    # x: (B, H, T, head_dim)
    T = x.size(-2)
    x1, x2 = x[..., 0::2], x[..., 1::2]
    c, s = cos[:T], sin[:T]
    rot1 = x1 * c - x2 * s
    rot2 = x1 * s + x2 * c
    return torch.stack((rot1, rot2), dim=-1).flatten(-2)


cos, sin = rope_freqs(64, 128)
q = torch.randn(1, 4, 16, 64)
print(apply_rope(q, cos, sin).shape)
