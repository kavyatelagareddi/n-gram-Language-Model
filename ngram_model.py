import re
import random
from collections import defaultdict

# 1. Load & Preprocess Text
def preprocess(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    tokens = text.split()
    return tokens

# 2. Build 5-gram Model
def build_5gram_model(tokens):
    model = defaultdict(list)
    for i in range(len(tokens) - 4):
        context = tuple(tokens[i:i+4])
        next_word = tokens[i+4]
        model[context].append(next_word)
    return model

# 3. Text Generation
def generate_text(model, seed, length=50):
    seed = seed.lower().split()
    if len(seed) < 4:
        raise ValueError("Seed text must have at least 4 words")

    result = seed[:]
    for _ in range(length):
        context = tuple(result[-4:])
        if context not in model:
            break
        next_word = random.choice(model[context])
        result.append(next_word)

    return " ".join(result)

# 4. Main Program
with open("poe_corpus.txt", "r", encoding="utf-8") as f:
    text = f.read()

tokens = preprocess(text)
model = build_5gram_model(tokens)

samples = [
    "This analyzing tendency of",
    "I have not forgotten",
    "In double proof of"
]


for s in samples:
    print("\nInput:", s)
    print("Output:", generate_text(model, s))
