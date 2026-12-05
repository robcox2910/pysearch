---
title: "Build your own search engine in Python, step by step"
description: "A hands-on tutorial: build a working search engine in about 60 lines of plain Python, with a tokeniser, an inverted index and TF-IDF ranking."
---

# Build your own search engine, step by step

In this tutorial you'll write a small search engine from nothing, in about
60 lines of plain Python. No libraries, nothing to install: just Python 3.10
or newer and a text editor.

By the end it will take a pile of pages, find the ones that match what you
type, and put the best match first. That's the same three ideas every
search engine is built on, including the big ones. PySearch, the full
project these docs describe, is the grown-up version of what you're about
to write.

Make a new file called `tiny_search.py` and build it up as you go.

## Step 1: Cut the Text Into Word Cards

A computer can't search "The T. rex was a huge dinosaur!" as one long
string very well. So first you chop it into words: lowercase everything,
throw away the punctuation, and split on spaces. You also throw away the
boring words like "the", "a" and "was", called *stop words*, because
nearly every page has them, so they tell you nothing.

```python
import math
import string

STOP_WORDS = {"a", "an", "and", "are", "is", "the", "to", "of", "in", "on", "it", "that", "with", "was"}


def tokenize(text):
    """Cut text into lowercase word cards, dropping punctuation and stop words."""
    cleaned = text.lower().translate(str.maketrans("", "", string.punctuation))
    return [word for word in cleaned.split() if word not in STOP_WORDS]
```

Try it:

```python
print(tokenize("The T. rex was a huge dinosaur!"))
```

```text
['t', 'rex', 'huge', 'dinosaur']
```

The full stop vanished from "T.", "The" and "was" were binned, and
everything is lowercase, so "Dinosaur" and "dinosaur" will count as the
same word.

## Step 2: Fill in the Notebook

You could search by reading every page each time, but that gets slow
fast. Instead, read every page once, up front, and keep a notebook that
goes from each word to the pages that contain it. That notebook is called
an inverted index, and it works like the index at the back of a textbook.

In Python it's a dictionary of dictionaries: word, then page, then how
many times the word appears on that page.

```python
class SearchEngine:
    """A tiny search engine: an inverted index plus TF-IDF ranking."""

    def __init__(self):
        self.index = {}  # word -> {document id: how many times it appears}
        self.documents = set()

    def add(self, doc_id, text):
        """File every word of a document in the notebook."""
        self.documents.add(doc_id)
        for word in tokenize(text):
            counts = self.index.setdefault(word, {})
            counts[doc_id] = counts.get(doc_id, 0) + 1
```

Give it a small library:

```python
engine = SearchEngine()
engine.add("trex", "The T. rex was a huge dinosaur with tiny arms and huge teeth")
engine.add("volcano", "A volcano erupts hot lava and ash")
engine.add("fossils", "Fossils show us how a dinosaur lived. Dinosaur bones turn to stone")
engine.add("birds", "Birds are living dinosaurs that fly and sing")
engine.add("lava", "Lava cools and hardens into new rock")

print(engine.index["dinosaur"])
print(engine.index["lava"])
```

```text
{'trex': 1, 'fossils': 2}
{'volcano': 1, 'lava': 1}
```

"dinosaur" is on the trex page once and the fossils page twice. Looking a
word up is now a single dictionary lookup, however many pages you have.

## Step 3: Put the Best Page First

Finding the pages is half the job. If both trex and fossils mention
dinosaurs, which should come first? Search engines answer that with
TF-IDF, which multiplies two numbers together. TF (term frequency) is how
many times the word appears on this page: more mentions, more relevant.
IDF (inverse document frequency) is how rare the word is across all the
pages, worked out as `log(total pages / pages with the word)`. A word on
every page scores 0, and a rare word scores high.

Add this method to `SearchEngine`:

<!-- fmt:off -->
```python
    def score(self, word, doc_id):
        """How well does this one word match this document? TF times IDF."""
        postings = self.index.get(word, {})
        if doc_id not in postings:
            return 0.0
        tf = postings[doc_id]
        idf = math.log(len(self.documents) / len(postings))
        return tf * idf
```
<!-- fmt:on -->

"dinosaur" is on 2 of the 5 pages, so its IDF is `log(5 / 2)`, about
0.916. The fossils page mentions it twice, so it scores about 1.833, and
trex, with one mention, about 0.916.

## Step 4: Search for Several Words at Once

Last, the `search` method itself. Cut the question into word cards the
same way as the pages, keep only the pages that contain *every* word,
add up each page's scores, and sort so the best comes first. Add it to
`SearchEngine` too:

<!-- fmt:off -->
```python
    def search(self, query):
        """Find documents containing every query word, best match first."""
        words = tokenize(query)
        if not words:
            return []
        matches = set(self.index.get(words[0], {}))
        for word in words[1:]:
            matches &= set(self.index.get(word, {}))
        results = [(doc_id, sum(self.score(w, doc_id) for w in words)) for doc_id in matches]
        return sorted(results, key=lambda pair: (-pair[1], pair[0]))
```
<!-- fmt:on -->

`&=` keeps only the pages that are in both sets, which is how "dinosaur
bones" finds pages with dinosaurs *and* bones. Sorting by `-score` puts
the highest score first, and ties are broken by name so the order is
always the same.

## The Whole Program

Here's everything together, with a little demo at the bottom. Save it as
`tiny_search.py` and run `python tiny_search.py`:

<!-- tutorial:program:start -->
```python
import math
import string

STOP_WORDS = {"a", "an", "and", "are", "is", "the", "to", "of", "in", "on", "it", "that", "with", "was"}


def tokenize(text):
    """Cut text into lowercase word cards, dropping punctuation and stop words."""
    cleaned = text.lower().translate(str.maketrans("", "", string.punctuation))
    return [word for word in cleaned.split() if word not in STOP_WORDS]


class SearchEngine:
    """A tiny search engine: an inverted index plus TF-IDF ranking."""

    def __init__(self):
        self.index = {}  # word -> {document id: how many times it appears}
        self.documents = set()

    def add(self, doc_id, text):
        """File every word of a document in the notebook."""
        self.documents.add(doc_id)
        for word in tokenize(text):
            counts = self.index.setdefault(word, {})
            counts[doc_id] = counts.get(doc_id, 0) + 1

    def score(self, word, doc_id):
        """How well does this one word match this document? TF times IDF."""
        postings = self.index.get(word, {})
        if doc_id not in postings:
            return 0.0
        tf = postings[doc_id]
        idf = math.log(len(self.documents) / len(postings))
        return tf * idf

    def search(self, query):
        """Find documents containing every query word, best match first."""
        words = tokenize(query)
        if not words:
            return []
        matches = set(self.index.get(words[0], {}))
        for word in words[1:]:
            matches &= set(self.index.get(word, {}))
        results = [(doc_id, sum(self.score(w, doc_id) for w in words)) for doc_id in matches]
        return sorted(results, key=lambda pair: (-pair[1], pair[0]))


if __name__ == "__main__":
    engine = SearchEngine()
    engine.add("trex", "The T. rex was a huge dinosaur with tiny arms and huge teeth")
    engine.add("volcano", "A volcano erupts hot lava and ash")
    engine.add("fossils", "Fossils show us how a dinosaur lived. Dinosaur bones turn to stone")
    engine.add("birds", "Birds are living dinosaurs that fly and sing")
    engine.add("lava", "Lava cools and hardens into new rock")

    for query in ["dinosaur", "huge", "dinosaur bones", "lava", "unicorn"]:
        results = [(doc_id, round(score, 3)) for doc_id, score in engine.search(query)]
        print(query, "->", results)
```
<!-- tutorial:program:end -->

<!-- tutorial:output:start -->
```text
dinosaur -> [('fossils', 1.833), ('trex', 0.916)]
huge -> [('trex', 3.219)]
dinosaur bones -> [('fossils', 3.442)]
lava -> [('lava', 0.916), ('volcano', 0.916)]
unicorn -> []
```
<!-- tutorial:output:end -->

That's a real search engine. "huge" scores highest of all because it's
both rare (only on the trex page) and mentioned twice there. "dinosaur
bones" only finds the fossils page, since it's the only one with both
words. And "unicorn" finds nothing, without reading a single page.

## Make It Better

Look closely at the "dinosaur" results: the birds page is missing, even
though it says "dinosaurs". Your engine thinks "dinosaur" and
"dinosaurs" are different words. Fixing that is the first of several
upgrades, and PySearch shows one way to do each:

- Match "dinosaurs" to "dinosaur". Trim words to their root before
  filing them, called *stemming*. See [the tokeniser](concepts/tokenizer.md).
- Search with OR and NOT. Turn the question into a little tree
  instead of a list of words. See [the query parser](concepts/query-parser.md).
- Remember the library between runs. Save the pages to a JSON file
  and rebuild the notebook when you load it. See [saving your index](concepts/saving.md).
- Understand the ranking more deeply. See [TF-IDF](concepts/tfidf.md),
  including what happens when a word is on every page.

Or install PySearch and compare its answers with yours:
`pip install fromscratch-pysearch`.

<!-- series:next-tutorial:start -->
## What's Next

Want to go deeper? The [PySearch docs](index.md) explain every idea from this tutorial in more detail and show what the full project can do.

Next tutorial: [PyMQ](https://robcox2910.github.io/pymq/tutorial/): you'll build a bakery-counter message queue where messages wait in line, come back if dropped, and go out as newsletters.

Or pick any other tutorial from the [Build It Yourself](https://robcox2910.github.io/tutorials/) page. Each one stands on its own, so you can start wherever you like.
<!-- series:next-tutorial:end -->
