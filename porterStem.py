
def porter_stem(word):

    if word.endswith("sses"):
        word = word[:-2]      
    elif word.endswith("ies"):
        word = word[:-2]      
    elif word.endswith("ss"):
        pass                  
    elif word.endswith("s"):
        word = word[:-1]

    if word.endswith("eed"):
        word = word[:-1]      
    elif word.endswith("ed"):
        word = word[:-2]
    elif word.endswith("ing"):
        word = word[:-3]

    suffixes = ["ational", "tional", "izer", "fulness",
                "ousness", "iveness", "ment", "ness",
                "ful", "able", "ible"]

    for suf in suffixes:
        if word.endswith(suf):
            word = word[:-len(suf)]
            break

    if word.endswith("e"):
        word = word[:-1]

    return word

text = input("Enter words separated by space: ")

words = text.split()

print("\nStemmed Words:")

for w in words:
    print(w, "→", porter_stem(w))