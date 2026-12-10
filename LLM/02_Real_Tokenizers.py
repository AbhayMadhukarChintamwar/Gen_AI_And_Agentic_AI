import tiktoken

enc = tiktoken.get_encoding("cl100k_base")
ids = enc.encode("Tokenization is surprisingliy important!")
print(ids)
print([enc.decode([i]) for i in ids])
print("token count:", len(ids))

from transformers import AutoTokenizer

tk = AutoTokenizer.from_pretrained("gpt2")
print(tk("Hello, world!")["input_ids"])
print(tk.convert_ids_to_tokens(tk("Hello, world!")["input_ids"]))
