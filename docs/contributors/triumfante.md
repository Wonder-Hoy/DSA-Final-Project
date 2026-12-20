TRIUMFANTE, JEMMA FAYE G.

Github username: jemmafaye13-hue | Branch Name: feature/autocomplete-autocorrect

Role

Autocomplete & Autocorrect Lead

Files

* `src/suggestions.py`: implements prefix autocomplete suggestions and typo autocorrect ("Did you mean?") from scratch

What I implemented

* Autocomplete: Builds a prefix tree (Trie) from the dataset vocabulary and returns top matching word completions as the user types.
* Autocorrect: Computes Levenshtein edit distance between misspelled input words and vocabulary words to suggest closest valid matches.

Data structures and algorithms (and why)

| Item | How it works | Why I chose it |
| --- | --- | --- |
| Trie (Prefix Tree) | Stores characters across nodes from root to end-of-word markers and traverses matching prefixes to collect word suggestions. | Fast prefix-based lookup without scanning the entire vocabulary on every keystroke, and straightforward to trace from scratch. |
| Levenshtein Edit Distance | Uses dynamic programming to count minimum insertions, deletions, and substitutions needed to turn one word into another. | Standard, reliable way to measure spelling similarity for typo suggestions while keeping implementation self-contained. |
