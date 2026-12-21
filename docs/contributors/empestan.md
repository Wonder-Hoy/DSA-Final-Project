# Emmanuel Ken C. Empestan
Github username: emmanpestan
Branch Name: gui

## Role
GUI Lead

## Files
- `src/gui.py`: Tkinter window that connects the indexing, ranking, and suggestion modules

## What I implemented
- **Search bar:** runs a search with the Enter key or the Search button.
- **Live autocomplete:** shows up to 6 suggestions for the word being typed, including in multi-word queries. Suggestions can be chosen with the arrow keys or the mouse.
- **"Did you mean?":** shows a clickable correction for misspelled words.
- **Ranked results:** lists up to 10 documents with their rank, title, and file name.
- **Scores:** the higher the score, the closer it is to the searched word or words.
- **Document preview:** shows the selected document with the query words highlighted.
- **Dataset loading:** looks for `dataset/docs/` near the project and in Downloads, and asks for the folder if it isn't found.

## Functions used from other members
| Function | Used for |
| :--- | :--- |
| `build_index()` | Loading and indexing the documents |
| `get_vocabulary()`, `get_frequency()` | Filling the autocomplete engine |
| `get_document()` | Getting titles and preview text |
| `search()` | Getting ranked results |
| `AutocompleteEngine.autocomplete()` | Live suggestions |
| `autocorrect_word()` | "Did you mean?" corrections |

## Test results
| Query | Expected #1 | Result |
| :--- | :--- | :---: |
| dijkstra | doc10 | doc10 -> doc06 -> doc24 |
| binary search | doc08 | doc08, doc04, doc06, doc09, doc28, doc16 |
| cache memory | doc15 | doc15, doc14, doc20, doc01 |
| inverted index | doc28 | doc28, doc03, |
| microcontroller | doc13 | doc13, doc17 |