import markovify

text = """
I love Python programming.
Python is a powerful programming language.
I enjoy learning artificial intelligence.
Artificial intelligence is changing the world.
Programming is fun and exciting.
I love building projects with Python.
Machine learning is a part of artificial intelligence.
Python is great for machine learning and data science.
I enjoy coding every day.
Coding helps me solve problems.
"""

model = markovify.Text(text)

for i in range(5):
    sentence = model.make_sentence(tries=100)
    print(sentence)