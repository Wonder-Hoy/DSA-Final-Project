# DSA Final Project: Search Engine with GUI

A desktop document search application built with Python and Tkinter, backed by custom data structures (`HashTable`, `MaxHeap`, `merge_sort`), a Trie-based autocomplete engine, Levenshtein autocorrect, and TF-IDF ranking with title boosting.

## Prerequisites

- **Python 3.12** with **Tkinter** enabled 
- A folder of `.txt` documents (by default, the app looks for `dataset/docs`).

## Project Structure

```text
main/
├── dataset/
│   └── docs/             # Default .txt documents folder
└── src/
    ├── data_structures.py
    ├── indexer.py
    ├── ranking.py
    ├── suggestions.py
    └── gui.py
```

## How to Run

From the directory containing `src/`:

```bash
src/gui.py
```

### Dataset Selection on Startup
1. The app automatically searches for a folder containing `.txt` files in `dataset/docs`
2. If no default folder is found, a **folder picker dialog** opens so you can choose a directory with `.txt` files.
3. If the chosen folder has no `.txt` files, an error dialog appears and the app exits.
4. Once loaded, the status bar displays how many documents were indexed
   
## Using the Application

### 1. Searching & Autocomplete
- Type your query into the search bar at the top.
- While typing a letter or digit (`KeyRelease`), up to **6** prefix completions appear in a dropdown list below the input box.
- **Navigate suggestions:** Press `Down` / `Up` to highlight an item, or click a suggestion with the mouse to apply it and run the search immediately.
- **Dismiss suggestions:** Press `Esc`.
- **Submit search:** Press `Enter` (selects the highlighted suggestion if the dropdown is open, otherwise runs the search) or click **Search**.

### 2. Autocorrect ("Did you mean?")
- After running a search, non-stopword words not found in the vocabulary are checked with `autocorrect_word`.
- If a closer match is found, a clickable blue underlined prompt appears: `Did you mean: <corrected query>?`.
- Click **Did you mean: ...** to replace the query bar with the suggested text and re-run the search.

### 3. Viewing Ranked Results
- Results appear in the table with **Rank**, **Title**, and **File** (ranked by coverage-weighted TF-IDF with a `1.5x` title boost; the top result is selected automatically when matches exist).
- Click any row to load its full text in the preview pane below.
- Non-stopword query terms found in the document are highlighted in yellow (`#ffe58a`).

## Keyboard & Mouse Shortcuts

| Action | Control |
| :--- | :--- |
| Open / update autocomplete dropdown | Type letters or digits in the search bar |
| Move through suggestions | `Up` / `Down` arrow keys |
| Select suggestion or run search | `Enter` or **Search** button |
| Hide autocomplete dropdown | `Esc` |
| Apply autocorrect suggestion | Click `Did you mean: ...` |
| Preview document & highlight hits | Click a row in the results table |

## Troubleshooting

- **`Dataset not found` error:** Verify the folder contains at least one `.txt` file, or place your files in `dataset/docs`.
- **No results returned:** Remove overly specific terms, check for typos against the **Did you mean** prompt, or confirm the text is inside `.txt` files.
- **Dropdown not showing:** Autocomplete only triggers when the last typed character is alphanumeric and matches existing indexed vocabulary prefixes.
