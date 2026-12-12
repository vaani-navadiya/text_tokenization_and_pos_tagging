import nltk
from nltk.tokenize import sent_tokenize, word_tokenize, wordpunct_tokenize

print("Enter the paragraph (press Enter on an empty line to finish):")
lines = []
while True:
    line = input()
    if not line:
        break
    lines.append(line)
data = "\n".join(lines)

words=word_tokenize(data)
print("Number of words:", len(words))
for i, word in enumerate(words, start=1):
    print(i,word)


tags = nltk.pos_tag(words)
print("Word         POS Tag")
print("-----------------------")

for word, tag in tags:
    print(f"{word:<15}{tag}")
