from transformers import AutoTokenizer

tk = AutoTokenizer.from_pretrained("Qwen/Qwen2.5-0.5B-Instruct")
messages = [
    {"role": "system", "content": "You are a concise assistant."},
    {"role": "user", "content": "What is a token?"},
]
prompt = tk.apply_chat_template(messages, tokenize=False, add_generation_prompt=True)
print(prompt)
