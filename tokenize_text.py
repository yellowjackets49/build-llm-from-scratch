import re
text = "Hello, world. Is this-- a test?"
tokens = re.split(r'([,.;:?_!"()\']|--|\s)', text)
result = [token.strip() for token in tokens if token.strip()]
print(result)