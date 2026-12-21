"""Indexing: reads the dataset and builds the inverted index (word -> documents).
Uses only our own HashTable and merge_sort from data_structures.py.
"""
import os

from data_structures import HashTable, merge_sort

# dataset/docs is in the repo root, one folder above src/
DOCS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                        "dataset", "docs")

STOPWORDS = HashTable(128)
for _w in ("a an and are as at be because before between by can for from how in into "
           "is it its of on one or so such than that the their them these this to "
           "use uses using when where whether which while with").split():
    STOPWORDS.put(_w, True)


def tokenize(text):
    """Split text into lowercase runs of letters and digits."""
    words, current = [], []
    for ch in text.lower() + " ":
        if ch.isalnum():
            current.append(ch)
        elif current:
            words.append("".join(current))
            current = []
    return words


class Document:
    def __init__(self, filename, text):
        self.filename = filename
        self.text = text
        self.title = text.strip().split("\n")[0]


class Index:
    """Everything ranking needs, built once from the dataset."""

    def __init__(self):
        self.documents = []                  # Document objects, in file-name order
        self.postings = HashTable(2048)      # word -> HashTable(doc id as string -> count)
        self.frequency = HashTable(2048)     # word -> total occurrences in all documents
        self.title_words = []                # one HashTable of title words per document
        self.total_words = 0


def build_index(docs_folder=DOCS_DIR):
    """Read every .txt file in docs_folder and return an Index."""
    index = Index()
    names = [n for n in os.listdir(docs_folder) if n.endswith(".txt")]
    for doc_id, name in enumerate(merge_sort(names, key=lambda n: n)):
        with open(os.path.join(docs_folder, name), encoding="utf-8") as handle:
            doc = Document(name, handle.read())
        index.documents.append(doc)
        in_title = HashTable()
        for word in tokenize(doc.title):
            in_title.put(word, True)
        index.title_words.append(in_title)
        for word in tokenize(doc.text):
            postings = index.postings.get(word)
            if postings is None:
                postings = HashTable(4)
                index.postings.put(word, postings)
            key = str(doc_id)
            postings.put(key, postings.get(key, 0) + 1)
            index.frequency.put(word, index.frequency.get(word, 0) + 1)
            index.total_words += 1
    return index


def get_vocabulary(index):
    """Return every indexed word, in alphabetical order."""
    words = [word for word, _ in index.frequency.items()]
    return merge_sort(words, key=lambda w: w)


def get_frequency(index, word):
    """Return how many times word appears in all documents (0 if never)."""
    return index.frequency.get(word, 0)


def get_document(index, doc_name):
    """Return the Document with this file name, or None."""
    for doc in index.documents:
        if doc.filename == doc_name:
            return doc
    return None