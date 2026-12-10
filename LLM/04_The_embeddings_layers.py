import torch, torch.nn as nn

vocab_size, d_model = 50_000, 768
emb = nn.Embedding(vocab_size, d_model)
ids = torch.tensor([[15, 2301, 87, 4]])  # batch = 1, seq_len = 4
x = emb(ids)
print(x.shape)  # torch.Size([1, 4, 768])
print("embedding params:", vocab_size * d_model / 1e6, "M")
