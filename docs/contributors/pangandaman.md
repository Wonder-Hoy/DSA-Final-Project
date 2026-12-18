# Najer D. Pangandaman
Github username: Wonder-Hoy
Branch Name: feature/indexing-ranking

## Role
Indexing & Ranking Lead

## Files
- `src/data_structures.py`: HashTable, merge sort, MaxHeap (written from scratch)
- `src/indexer.py`: loads `dataset/docs/` and builds the inverted index
- `src/ranking.py`: scores documents and returns the top results

## What I implemented
- **Indexer:** tokenizes all 30 documents (lowercase letters and digits only), removes stopwords, and builds an inverted index (word -> documents -> count). It also stores each word's total frequency and the title words of each document.
- **Ranking:** TF-IDF scoring, with extra weight when a query word appears in the document title, and a coverage factor that favors documents matching more of the query words. It works for single-word and multi-word queries.
- **Top results:** scored documents go into a max heap, which gives the best results first. Ties are broken by file name order.

## Data structures and algorithms (and why)
| Item | How it works | Why I chose it |
| :--- | :--- | :--- |
| HashTable | Separate chaining, polynomial hash, doubles in size at 0.75 load | Average O(1) lookup for the index, with no built-in dict allowed |
| Inverted index | word -> HashTable of document -> count | Search only visits documents that contain the query words |
| Merge sort | Stable, O(n log n) | Sorts file names and the vocabulary |
| MaxHeap | Array-based binary heap, O(log n) push and pop | Gets the best-scoring documents first without sorting everything |
| TF-IDF | (1 + log tf) x (log(N/df) + 1) | Rare words count more, and repeated words have diminishing returns |

## Functions other members use
- `build_index()`
- `search(index, query, top_k=10)` returns `[(filename, score)]`, best first
- `get_vocabulary(index)` returns all words, sorted
- `get_frequency(index, word)`
- `get_document(index, filename)`

## Test results
Index: 30 documents, 2,855 words, 1,164 unique words (matches `STANDARD_TEST_CASES.md`).

| Query | Expected #1 | Result |
| :--- | :--- | :---: |
| dijkstra | doc10 | Pass |
| binary search | doc08 | Pass |
| cache memory | doc15 | Pass |
| inverted index | doc28 | Pass |
| microcontroller | doc13 | Pass |