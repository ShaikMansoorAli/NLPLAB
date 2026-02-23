
print("Enter text (press Enter twice to end):")

lines = []
while True:
    line = input()
    if line == "":
        break
    lines.append(line)

text = "\n".join(lines)


paragraphs = text.split("\n")

print("\nDetected Topics:\n")

topic_num = 1
for para in paragraphs:
    if para.strip() != "":
        print("Topic", topic_num, ":", para.strip())
        print()
        topic_num += 1