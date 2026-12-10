import torch, torch.nn as nn

a, b = torch.randn(768), torch.randn(768)
cos = nn.functional.cosine_similarity(a, b, dim=0)
print("cosine similarity:", cos.item())
