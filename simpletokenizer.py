import re

#opening the verdict sample text file
with open("the-verdict.txt", "r", encoding="utf-8") as f:
    raw_text = f.read()
#print("Total number of character:", len(raw_text))
#print(raw_text[:99])

#cleaning the text in preparation for tokenization
preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', raw_text)
preprocessed = [item.strip() for item in preprocessed if item.strip()]
#print(len(preprocessed))

all_words = sorted(set(preprocessed))
vocab_size = len(all_words)
#print(vocab_size)

vocab = {token:integer for integer,token in enumerate(all_words)}

# Add special tokens to vocabulary
vocab["<|endoftext|>"] = len(vocab)
vocab["<|unk|>"] = len(vocab)

for i, item in enumerate(vocab.items()):
    #print(item)
    if i >= 50:
        break

class SimpleTokenizerV2:
    def __init__(self, vocab):
        self.str_to_int = vocab #stores vocabulary as a class attribute for access in encode and decode
        self.int_to_str = {i:s for s,i in vocab.items()} #creates an inverse vocabulary that maps token IDs back to original token text

    def encode(self, text):
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text) #processes input text into token IDs
        preprocessed = [
            item.strip() for item in preprocessed if item.strip()
        ]
        preprocessed = [item if item in self.str_to_int
                        else "<|unk|>" for item in preprocessed]

        ids = [self.str_to_int[s] for s in preprocessed]
        return ids

    def decode(self, ids):
        text = " ".join([self.int_to_str[i] for i in ids]) #converts token IDs back to text

        text = re.sub(r'\s+([,.:;?_!"()\']|--)', r'\1 ', text) #removes spaces before the specified puncutation
        return text


#print(len(vocab.items()))

#for i, item in enumerate(list(vocab.items())[-5:]):
    #print(item)

text1 = "Hello, do you like tea?"
text2 = "In the sunlit terraces of the palace."
text = " <|endoftext|> ".join((text1, text2))
#print(text)

#test the new tokenizer out on vocab
tokenizer = SimpleTokenizerV2(vocab)
print(tokenizer.encode(text))

print(tokenizer.decode(tokenizer.encode(text)))