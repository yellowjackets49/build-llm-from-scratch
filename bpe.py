import tiktoken
tokenizer = tiktoken.get_encoding("gpt2")

#open source text and encode for raw text
with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()

#encode the raw text from sample text
enc_text = tokenizer.encode(raw_text)
print(len(enc_text))

enc_sample = enc_text[50:]

#creating shifted input tokens
context_size = 4
X = enc_sample[:context_size]
y = enc_sample[1:context_size+1]
print(f"X:   {X}")
print(f"y:   {y}")

for i in range(1, context_size+1):
    context = enc_sample[:i]
    desired = enc_sample[i]
    print(tokenizer.decode(context), "------>", tokenizer.decode([desired]))