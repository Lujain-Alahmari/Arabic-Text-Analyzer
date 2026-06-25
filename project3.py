from collections import Counter
import re

print("Arabic Text Analyzer")
print("-" * 30)

text = input("Enter Arabic text:\n")

# Count characters
character_count = len(text)

# Count words
words = text.split()
word_count = len(words)

# Count sentences
sentences = re.split(r'[.!؟]', text)
sentence_count = len([s for s in sentences if s.strip()])

# Most common words
common_words = Counter(words).most_common(5)

print("\nAnalysis Results")
print("-" * 30)
print(f"Characters: {character_count}")
print(f"Words: {word_count}")
print(f"Sentences: {sentence_count}")

print("\nMost Common Words:")
for word, count in common_words:
    print(f"{word}: {count}")