# PRODIGY_GA_03 - Text Generation using Markov Chains

This is a small Python project that generates text using Markov Chains. Basically, it looks at a piece of text, learns which words tend to follow which other words, and then uses that to spit out new sentences that (hopefully) sound like they could belong in the original text.

I built this as part of my Generative AI internship at Prodigy InfoTech.

## What it does

You give it a text file, it trains a simple Markov model on that text, and then generates a few new sentences based on the word patterns it picked up. Nothing fancy, no deep learning here — just probabilities of what word usually comes next.

## Tech used

- Python
- Markovify (does the heavy lifting for building the chain and generating sentences)
- NLTK (used for tokenizing text)

## Files in this repo

- `main.py` - the actual program
- `data.txt` - the text I used to train the model
- `requirements.txt` - libraries you need to install
- `README.md` - this file

## Running it

First install the requirements:

```bash
pip install -r requirements.txt
```

Then just run:

```bash
python3 main.py
```

It'll print out a handful of generated sentences to the terminal.

## Example output

```
Machine learning is a part of artificial intelligence.
Programming helps solve problems.
Python is widely used in machine learning.
```

(Your output will look different every time you run it since the generation is randomized.)

## Notes / things I learned

- How Markov Chains actually work under the hood - it's simpler than I expected, honestly just word-to-word probability.
- Text generation doesn't need a huge neural network to produce something readable; a good chunk of it comes down to having enough training text.
- The bigger and more varied your `data.txt` is, the better and more coherent the sentences turn out. With a small dataset like mine, you sometimes get sentences that are grammatically fine but a bit random in meaning.
- Reading and cleaning text data in Python, and how NLTK helps split text into sentences/tokens.
- Basic usage of the Markovify library - `markovify.Text()` to build the model and `.make_sentence()` to generate from it.

## Possible improvements

If I keep working on this, I'd want to try training it on a much bigger dataset, maybe experiment with the state size (how many previous words it looks at), and see if combining it with NLTK's POS tagging makes the sentences more grammatically consistent.

---
Internship Task 3 - Prodigy InfoTech, Generative AI Internship
