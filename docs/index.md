---
title: "Build your own search engine in Python"
description: "A full-text search engine built from scratch in Python: tokenising, an inverted index, TF-IDF ranking and boolean queries, explained simply."
---

# PySearch: Build Your Own Search Engine in Python

A search engine is like a librarian who has read every book and remembers
which words are in each one, so she can answer "which books mention
dinosaurs?" without opening a single book. PySearch is a search engine
built from scratch, so you can see how that memory is made and used.

## What You'll Learn

- How text is cut into words, tidied up and trimmed to its root.
- How an inverted index finds every document with a word in it straight away.
- How TF-IDF scores each result so the most relevant one comes first.
- How a query like `cat AND NOT dog` is read and answered.
- How the whole library is saved to a file and loaded back.

## Where to Start

1. Build one yourself first: the [step-by-step tutorial](tutorial.md) has
   you write a working search engine in about 60 lines of plain Python.
2. Then read [Tokeniser](concepts/tokenizer.md) to see how text gets
   broken into searchable pieces.
3. After that, follow the menu in order. Each page builds on the one
   before.

## Install

You need Python 3.14 or newer. Install PySearch with pip, Python's tool for
installing packages, which comes with Python:

```bash
pip install fromscratch-pysearch
```

PySearch is a library, so there's no command to run. Try this in a Python
file:

```python
from pysearch.engine import SearchEngine

engine = SearchEngine()
engine.add("1", "Dinosaurs lived millions of years ago")
engine.add("2", "A volcano erupted near the dinosaur nest")
engine.add("3", "Cats and dogs are popular pets")

for doc_id, score in engine.search("dinosaur"):
    print(doc_id, round(score, 3))
```

It finds both dinosaur documents (the tokeniser turns "Dinosaurs" into
"dinosaur") and prints each one's ID and score:

```
1 0.405
2 0.405
```

Or get the whole series at once with `pip install fromscratch-pystack`.
To read the code or run the tests, clone it from
[GitHub](https://github.com/robcox2910/pysearch) and install
[uv](https://docs.astral.sh/uv/getting-started/installation/), then run
`uv sync --all-extras` and `uv run pytest` inside the folder.

## The Librarian Who Read Every Book

Imagine a librarian who has read every single book in the library.
When you ask "Which books mention dinosaurs?", they instantly rattle
off a list -- no searching required. They already know.

A **search engine** does the same thing for text. Before you search,
it reads every document and builds an **index** -- a giant lookup
table that maps every word to the documents it appears in. When you
search, it just looks up the word in the index. Instant results.

## How Google Works (Simplified)

```
Step 1: CRAWL -- read every webpage
Step 2: INDEX -- for each word, note which pages contain it
Step 3: RANK  -- when someone searches, find matching pages
                  and sort by relevance
```

PySearch builds steps 2 and 3 from scratch.

## The Big Ideas

### 1. Tokenisation -- Breaking Text into Words

Before indexing, we break text into individual words (tokens):

```
"The quick brown fox" → ["the", "quick", "brown", "fox"]
```

We also **normalise** -- lowercase everything, remove punctuation,
so "Fox" and "fox" match.

> This first split keeps every word so you can see the raw pieces. Two more
> tidy-up steps come next: **stop-word removal** (dropping boring words like
> "the") and **stemming** (turning "foxes" into "fox"). With those added, our
> real tokeniser would return `["quick", "brown", "fox"]`.

### 2. Inverted Index -- The Magic Data Structure

A normal index maps documents to words (like a table of contents).
An **inverted** index flips it: it maps words to documents.

```
Normal:     Book 1 → ["the", "cat", "sat"]
            Book 2 → ["the", "dog", "ran"]

Inverted:   "the" → [Book 1, Book 2]
            "cat" → [Book 1]
            "dog" → [Book 2]
            "sat" → [Book 1]
            "ran" → [Book 2]
```

Searching for "cat" → instantly get [Book 1]. No scanning needed!

### 3. Ranking -- Which Results Come First?

Not all matches are equal. A document mentioning "dinosaur" 50 times
is probably more relevant than one mentioning it once. **TF-IDF**
(Term Frequency - Inverse Document Frequency) scores each result:

- **TF**: How often the word appears in THIS document (more = better)
- **IDF**: How rare the word is across ALL documents (rarer = better)

A word that appears often in one document but rarely in others gets
a high score. Common words like "the" get a low score.

## Our Building Blocks

| Concept | Analogy | What It Does |
|---------|---------|-------------|
| **Tokeniser** | Cutting sentences into word cards | Break text into searchable pieces |
| **Inverted Index** | The librarian's memory | Map words → documents |
| **TF-IDF** | Relevance scoring | Rank results by importance |
| **Query Parser** | Understanding your question | Parse "cat AND dog" into a structured query |
| **Search Engine** | The librarian herself | Tie everything together |

## The Concepts in Order

1. [Tokeniser](concepts/tokenizer.md): cutting sentences into word cards
2. [Inverted Index](concepts/inverted-index.md): the librarian's memory
3. [TF-IDF](concepts/tfidf.md): which results come first
4. [Query Parser](concepts/query-parser.md): understanding your question
5. [Saving Your Index](concepts/saving.md): the librarian's notebook

Then [Property Testing](property-testing.md) shows how PySearch checks all
of this works for any library and any question.

This project is part of the [From scratch in Python](https://robcox2910.github.io/) series.
