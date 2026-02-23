
text = input("Enter a paragraph: ")


sentences = []
sentence = ""

for ch in text:
    if ch in ".!?":
        if sentence.strip() != "":
            sentences.append(sentence.strip())
        sentence = ""
    else:
        sentence += ch


if sentence.strip() != "":
    sentences.append(sentence.strip())


words = []
word = ""

for ch in text:
    if ch.isalnum():   
        word += ch
    else:
        if word != "":
            words.append(word)
            word = ""


if word != "":
    words.append(word)


characters = []
for ch in text:
    characters.append(ch)


print("\nSentence Tokens:")
for s in sentences:
    print(s)

print("\nWord Tokens:")
print(words)

print("\nCharacter Tokens:")
print(characters)