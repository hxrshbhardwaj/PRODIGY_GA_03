import markovify

with open("data.txt", "r", encoding="utf-8") as f:
    text = f.read()

model = markovify.NewlineText(text)

print("Generated Sentences:\n")

for i in range(10):
    sentence = model.make_short_sentence(100)
    if sentence:
        print(f"{i+1}. {sentence}")