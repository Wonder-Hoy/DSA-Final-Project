"""Tkinter GUI for the search engine. Run: python src/gui.py"""
import tkinter as tk
from pathlib import Path
from tkinter import ttk, messagebox, filedialog

from indexer import (STOPWORDS, tokenize, build_index, get_vocabulary,
                     get_frequency, get_document)
from ranking import search
from suggestions import AutocompleteEngine, autocorrect_word


class SearchApp:
    def __init__(self, root, index):
        self.root, self.index = root, index
        self.engine = AutocompleteEngine()
        for word in get_vocabulary(index):
            self.engine.insert(word, get_frequency(index, word))
        self.results, self.correction = [], ""

        root.title("Document Search")
        root.geometry("760x600")
        main = ttk.Frame(root, padding=14)
        main.pack(fill="both", expand=True)

        bar = ttk.Frame(main)
        bar.pack(fill="x")
        self.query = tk.StringVar()
        self.entry = ttk.Entry(bar, textvariable=self.query, font=("Segoe UI", 13))
        self.entry.pack(side="left", fill="x", expand=True)
        ttk.Button(bar, text="Search", command=self.run_search).pack(side="left", padx=(8, 0))

        self.did_you_mean = tk.Label(main, fg="#1a56c4", cursor="hand2", anchor="w",
                                     font=("Segoe UI", 11, "underline"))
        self.did_you_mean.pack(fill="x", pady=(6, 0))
        self.did_you_mean.bind("<Button-1>", self.use_correction)
        self.status = ttk.Label(main, text=f"{len(index.documents)} documents indexed")
        self.status.pack(anchor="w", pady=4)

        self.table = ttk.Treeview(main, columns=("rank", "title", "file", "score"),
                                  show="headings", height=10)
        for name, label, width in (("rank", "Rank", 50), ("title", "Title", 420),
                                   ("file", "File", 150), ("score", "Score", 80)):
            self.table.heading(name, text=label)
            self.table.column(name, width=width, stretch=name == "title")
        self.table.pack(fill="x")
        self.table.bind("<<TreeviewSelect>>", self.show_document)

        self.preview = tk.Text(main, wrap="word", font=("Segoe UI", 11), height=10,
                               state="disabled")
        self.preview.pack(fill="both", expand=True, pady=(10, 0))
        self.preview.tag_configure("hit", background="#ffe58a")

        self.box = tk.Listbox(root, font=("Segoe UI", 12), activestyle="none")
        self.box.bind("<ButtonRelease-1>", self.click_suggestion)
        self.entry.bind("<KeyRelease>", self.update_suggestions)
        self.entry.bind("<Down>", lambda e: self.move(1))
        self.entry.bind("<Up>", lambda e: self.move(-1))
        self.entry.bind("<Return>", self.on_enter)
        self.entry.bind("<Escape>", lambda e: self.box.place_forget())
        self.entry.focus()

    def update_suggestions(self, event=None):
        if event and event.keysym in ("Up", "Down", "Return", "Escape"):
            return
        text = self.query.get().lower()
        words = tokenize(text)
        matches = []
        if words and text[-1].isalnum():
            matches = self.engine.autocomplete(words[-1], limit=6)
        if not matches or matches == words[-1:]:
            self.box.place_forget()
            return
        self.box.delete(0, "end")
        for match in matches:
            self.box.insert("end", " ".join(words[:-1] + [match]))
        self.box.config(height=len(matches))
        self.box.place(in_=self.entry, x=0, rely=1, relwidth=1)
        self.box.lift()

    def move(self, step):
        if self.box.winfo_ismapped():
            current = self.box.curselection()
            i = current[0] + step if current else (0 if step > 0 else self.box.size() - 1)
            i %= self.box.size()
            self.box.selection_clear(0, "end")
            self.box.selection_set(i)
        return "break"

    def choose(self, i):
        self.query.set(self.box.get(i))
        self.entry.icursor("end")
        self.run_search()

    def click_suggestion(self, event):
        self.choose(self.box.nearest(event.y))

    def on_enter(self, event):
        if self.box.winfo_ismapped() and self.box.curselection():
            self.choose(self.box.curselection()[0])
        else:
            self.run_search()

    def corrected(self, words):
        fixed = []
        for word in words:
            if word in STOPWORDS or word in self.engine.vocabulary or word.isdigit():
                fixed.append(word)
            else:
                best = autocorrect_word(word, self.engine.vocabulary, limit=1)
                fixed.append(best[0] if best else word)
        return fixed

    def run_search(self):
        self.box.place_forget()
        query = self.query.get().strip()
        words = tokenize(query)
        fixed = self.corrected(words)
        self.correction = " ".join(fixed) if fixed != words else ""
        self.did_you_mean.config(
            text=f"Did you mean: {self.correction}?" if self.correction else "")
        self.results = search(self.index, query)

        self.table.delete(*self.table.get_children())
        self.set_preview("")
        for i, (name, score) in enumerate(self.results):
            title = get_document(self.index, name).title
            self.table.insert("", "end", iid=str(i),
                              values=(i + 1, title, name, f"{score:.3f}"))
        if not words:
            message = "Type something to search."
        elif not self.results:
            message = "No documents match. Try other words."
        else:
            message = f"Top {len(self.results)} results"
        self.status.config(text=message)
        if self.results:
            self.table.selection_set("0")

    def use_correction(self, event):
        if self.correction:
            self.query.set(self.correction)
            self.run_search()

    def set_preview(self, text):
        self.preview.config(state="normal")
        self.preview.delete("1.0", "end")
        self.preview.insert("1.0", text)
        self.preview.config(state="disabled")

    def show_document(self, event=None):
        selected = self.table.selection()
        if not selected:
            return
        name = self.results[int(selected[0])][0]
        self.set_preview(get_document(self.index, name).text)
        for word in tokenize(self.query.get()):
            if word in STOPWORDS:
                continue
            start, length = "1.0", tk.IntVar()
            while True:
                start = self.preview.search(rf"\m{word}\M", start, "end", regexp=True,
                                            nocase=True, count=length)
                if not start:
                    break
                end = f"{start}+{length.get()}c"
                self.preview.tag_add("hit", start, end)
                start = end


def find_docs():
    """Look for dataset/docs near the project, then in Downloads."""
    here = Path(__file__).resolve().parent
    for base in (here, here.parent, Path.home() / "Downloads"):
        for pattern in ("dataset/docs", "*/dataset/docs", "*/*/dataset/docs"):
            for folder in base.glob(pattern):
                if any(folder.glob("*.txt")):
                    return folder
    return None


def main():
    root = tk.Tk()
    root.withdraw()
    folder = find_docs() or filedialog.askdirectory(
        title="Choose the folder with the .txt files")
    if not folder or not any(Path(folder).glob("*.txt")):
        messagebox.showerror("Dataset not found", "No .txt files were found.")
        return
    SearchApp(root, build_index(str(folder)))
    root.deiconify()
    root.mainloop()


if __name__ == "__main__":
    main()
