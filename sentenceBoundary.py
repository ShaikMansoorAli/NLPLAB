

text = input("Enter a paragraph: ")

sentences = []
sentence = ""


for ch in text:
    if ch == '.' or ch == '!' or ch == '?':
        if sentence.strip() != "":
            sentences.append(sentence.strip())
        sentence = ""
    else:
        sentence += ch


if sentence.strip() != "":
    sentences.append(sentence.strip())


print("\nDetected Sentences:")
for i in range(len(sentences)):
    print(i + 1, ".", sentences[i])