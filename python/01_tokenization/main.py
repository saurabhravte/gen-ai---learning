import tiktoken

enc = tiktoken.encoding_for_model("gpt-4o")

text = "Hey, there! My name is Saurabh"
tokens = enc.encode(text)

# Tokens: [25216, 11, 1354, 0, 3673, 1308, 382, 336, 4178, 25482]
print("Tokens:", tokens)

decoded = enc.decode([25216, 11, 1354, 0, 3673, 1308, 382, 336, 4178, 25482])
print("Decoded:", decoded)
#Decoded: Hey, there! My name is Saurabh