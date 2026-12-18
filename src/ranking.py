"""Ranking: TF-IDF scoring with a title boost; the top results come from a max heap.
"""
import math

from data_structures import HashTable, MaxHeap
from indexer import STOPWORDS, tokenize

TITLE_BOOST = 1.5     # extra weight when a query word is in the document title


def search(index, query, top_k=10):
    """Return [(doc_name, score)], best first."""
    terms, seen = [], HashTable()
    for word in tokenize(query):
        if word not in seen and word not in STOPWORDS:
            seen.put(word, True)
            terms.append(word)
    scores, matched = HashTable(64), HashTable(64)
    for term in terms:
        postings = index.postings.get(term)
        if postings is None:
            continue
        idf = math.log(len(index.documents) / postings.size) + 1
        for key, count in postings.items():
            weight = (1 + math.log(count)) * idf
            if term in index.title_words[int(key)]:
                weight += TITLE_BOOST * idf
            scores.put(key, scores.get(key, 0) + weight)
            matched.put(key, matched.get(key, 0) + 1)
    heap = MaxHeap()
    for key, score in scores.items():
        coverage = matched.get(key) / len(terms)     # favor docs with all words
        # the negative id breaks ties in file-name order
        heap.push((score * coverage, -int(key)), int(key))
    results = []
    while heap and len(results) < top_k:
        (score, _), doc_id = heap.pop()
        results.append((index.documents[doc_id].filename, score))
    return results