---
title: "How a search engine cuts text into words"
description: "How a tokeniser splits text into words, lowercases them, drops stop words and trims each word to its stem, with working Python code."
---

# Tokeniser

## Cutting Sentences into Word Cards

Imagine you have a sentence on a long strip of paper. You take
scissors and cut it into individual word cards. Then you lowercase
each card and throw away punctuation. That's **tokenisation**.

```
"The Quick, Brown Fox!" → ["the", "quick", "brown", "fox"]
```

The real tokeniser goes two steps further (stop words and stemming,
both explained below). Here it is on the same sentence:

```python
from pysearch.tokenizer import tokenize

print(tokenize("The Quick, Brown Fox!"))
# ['quick', 'brown', 'fox']

print(tokenize("Foxes played and played in the berries"))
# ['fox', 'play', 'play', 'berry']
```

## Why Tokenise?

Without tokenisation, searching for "fox" wouldn't match "Fox" or
"fox!" -- they'd be different strings. Tokenisation normalises
everything so matches work naturally.

## Stop Words

Some words are so common they're useless for searching: "the", "a",
"is", "and". These are **stop words** and we filter them out to keep
the index small and results relevant.

```
"The cat is on the mat" → ["cat", "mat"]
(removed: "the", "is", "on")
```

## Stemming (Simplified)

"played", "playing" and "plays" all come from the same root word: "play".
**Stemming** trims words back to a root so they match each other.

Our stemmer is deliberately simple: it snips common English endings like
"-ing", "-ed" and "-s". That works for many words, but not all. "running"
becomes "runn" (the doubled letter stays), and "ran" stays "ran", because a
word that changes its spelling can't be fixed by snipping an ending. Real
search engines use cleverer stemmers (such as Porter or Snowball) or a
dictionary. Trying one is a good exercise!

## What We Test

- Text is split into individual words.
- Everything is lowercased.
- Punctuation is removed.
- Stop words are filtered out.
- Basic stemming works (played → play).

## What's Next

Now that we have word cards, let's build the lookup table.
Head to [Inverted Index](inverted-index.md).
