import string

class CharacterTokenizer:
    def __init__(self, extra_chars=""):
        # 1. Define Special Tokens (The "Infrastructure")
        self.special_tokens = ['<PAD>', '<UNK>', '<SOS>', '<EOS>']
        
        # 2. Define the Math Universe (The "Alphabet")
        # Standard digits: 0123456789
        digits = string.digits 
        # Standard operators and grouping
        operators = "+-*/^=()[]{}<>" 
        # Variables (lowercase and uppercase for algebra)
        variables = string.ascii_letters 
        # Extra symbols (Common in math/logic)
        symbols = ".,!?;:|_&%#$@\\" 
        
        # Combine everything
        raw_data = digits + operators + variables + symbols + " " + extra_chars
        
        # 3. Build unique character list
        self.chars = self.special_tokens + sorted(list(set(raw_data)))
        self.vocab_size = len(self.chars)

        # 4. Create mapping dictionaries
        self.stoi = {ch: i for i, ch in enumerate(self.chars)}
        self.itos = {i: ch for i, ch in enumerate(self.chars)}
        self.unk_id = self.stoi['<UNK>']

    def encode(self, s):
        return [self.stoi.get(c, self.unk_id) for c in s]

    def decode(self, l):
        return ''.join([self.itos[i] for i in l])

# --- Let's see the new Universe in Action ---
tokenizer = CharacterTokenizer()

# Complex math example
example = "f(x) = 2x^2 + 5x - 3"
encoded = tokenizer.encode(example)

print(f"New Vocab Size: {tokenizer.vocab_size}")
print(f"Original: {example}")
print(f"Encoded IDs: {encoded}")
print(f"Decoded: {tokenizer.decode(encoded)}")

# Let's check a specific ID to see the mapping
print(f"\nExample Mapping: Character '+' is ID {tokenizer.stoi['+']}")