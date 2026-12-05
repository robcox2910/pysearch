---
title: "How TF-IDF ranks search results"
description: "How TF-IDF scores documents so the most relevant result comes first, explained simply with a working search engine written in Python."
---

# TF-IDF

## The Relevance Score

If you search for "dinosaur", you might get lots of results. But which one
should be first? The one that mentions "dinosaur" 50 times, or the
one that mentions it once?

**TF-IDF** (Term Frequency × Inverse Document Frequency) answers
this:

### TF: How Often?

**Term Frequency** = how many times the word appears in THIS document.

```
Doc A: "The dinosaur ate the dinosaur food" → TF("dinosaur") = 2
Doc B: "I saw a dinosaur"                  → TF("dinosaur") = 1
```

Doc A is more about dinosaurs, so it scores higher.

### IDF: How Rare?

**Inverse Document Frequency** = how rare the word is across ALL
documents. Common words like "the" get a low score. Rare words like
"dinosaur" get a high score.

```
"the"      appears in 100/100 documents → IDF ≈ 0 (useless)
"dinosaur" appears in 3/100 documents   → IDF ≈ 3.5 (valuable!)
```

The formula PySearch uses is `log(N / df)`. `N` is the number of
documents, and `df` (document frequency) is how many of them contain the
word. `log` is the natural logarithm, a maths function that grows
slowly: `log(1)` is 0, and `log(100 / 3)` is about 3.5. It stops a very
rare word from getting a huge score.

### TF × IDF = Relevance

Multiply them: a word that appears often in ONE document but rarely
in others gets the highest score. That's your most relevant result.

> **Watch out:** with the plain `log(N / df)` formula, a word that lives in
> *every* document (or the only document in a one-document library) scores an
> IDF of exactly `0`, which zeroes out the whole TF-IDF score. Real search
> engines often "smooth" the formula -- for example `log(N / df) + 1` -- so a
> lone match still keeps a small positive score. Try wiring that in yourself as
> an exercise!

## Try It

```python
from pysearch.index import InvertedIndex
from pysearch.tfidf import compute_idf, compute_tf

index = InvertedIndex()
index.add_document("a", "The dinosaur ate the dinosaur food")
index.add_document("b", "I saw a dinosaur")
index.add_document("c", "I saw a volcano")

print(compute_tf("dinosaur", "a", index))  # 2.0
print(compute_tf("dinosaur", "b", index))  # 1.0
print(round(compute_idf("dinosaur", index), 4))  # 0.4055 (in 2 of 3 documents)
print(round(compute_idf("volcano", index), 4))   # 1.0986 (in 1 of 3 documents)
```

## What We Test

- TF increases with word frequency in a document.
- IDF increases with word rarity across documents.
- TF-IDF correctly ranks more relevant documents higher.
- Common words get low scores.

## What's Next

We can find and rank results. But how do we understand complex
queries? Head to [Query Parser](query-parser.md).
