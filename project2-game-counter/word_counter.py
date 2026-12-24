import os

folder = os.path.dirname(__file__)
path = os.path.join(folder, "sample.txt")

try:
    with open(path, "r", encoding="utf-8") as file:
        words = file.read().lower().split()
except FileNotFoundError:
    print("sample.txt not found.")
    words = []

counts = {}
for word in words:
    word = word.strip(".,!?;:\"'()")
    if word:
        counts[word] = counts.get(word, 0) + 1

if not counts:
    print("No words to count.")
else:
    top = sorted(counts.items(), key=lambda item: item[1], reverse=True)
    print("Top 10 words:")
    for word, count in top[:10]:
        print(word, "-", count)