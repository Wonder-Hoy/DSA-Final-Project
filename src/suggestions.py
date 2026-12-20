class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False
        self.frequency = 0


class AutocompleteEngine:
    def __init__(self):
        self.root = TrieNode()
        self.vocabulary = {}

    def insert(self, word, freq=1):
        word = word.lower().strip()
        if not word:
            return

        node = self.root
        for ch in word:
            if ch not in node.children:
                node.children[ch] = TrieNode()
            node = node.children[ch]

        node.is_end_of_word = True
        node.frequency += freq
        self.vocabulary[word] = self.vocabulary.get(word, 0) + freq

    def build_from_words(self, words):
        for w in words:
            self.insert(w, freq=1)

    def _collect_words(self, node, prefix, results):
        if node.is_end_of_word:
            results.append((prefix, node.frequency))

        for ch in sorted(node.children.keys()):
            self._collect_words(node.children[ch], prefix + ch, results)

    def autocomplete(self, prefix, limit=5):
        prefix = prefix.lower().strip()
        if not prefix:
            return []

        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return []
            node = node.children[ch]

        matches = []
        self._collect_words(node, prefix, matches)

        # Sort by highest frequency first, then alphabetically
        matches.sort(key=lambda item: (-item[1], item[0]))
        return [word for word, _ in matches[:limit]]


def levenshtein_distance(source, target):
    source = source.lower()
    target = target.lower()

    len_s = len(source)
    len_t = len(target)

    if len_s == 0:
        return len_t
    if len_t == 0:
        return len_s

    # DP table of size (len_s + 1) x (len_t + 1)
    dp = [[0] * (len_t + 1) for _ in range(len_s + 1)]

    for i in range(len_s + 1):
        dp[i][0] = i
    for j in range(len_t + 1):
        dp[0][j] = j

    for i in range(1, len_s + 1):
        for j in range(1, len_t + 1):
            cost = 0 if source[i - 1] == target[j - 1] else 1
            dp[i][j] = min(
                dp[i - 1][j] + 1,      # deletion
                dp[i][j - 1] + 1,      # insertion
                dp[i - 1][j - 1] + cost  # substitution
            )

    return dp[len_s][len_t]


def autocorrect_word(word, vocab, max_distance=2, limit=5):
    word = word.lower().strip()
    if not word:
        return []

    if word in vocab:
        return [word]

    candidates = []
    for candidate in vocab:
        # Quick length bound optimization
        if abs(len(candidate) - len(word)) > max_distance:
            continue
        dist = levenshtein_distance(word, candidate)
        if dist <= max_distance:
            freq = vocab[candidate] if isinstance(vocab, dict) else 1
            candidates.append((dist, -freq, candidate))

    candidates.sort()
    return [cand for _, _, cand in candidates[:limit]]


def suggest_queries(query, engine, limit=5):
    """
    Returns prefix completions if available; otherwise falls back to
    typo autocorrect suggestions ("Did you mean?").
    """
    clean_query = query.strip().lower()
    if not clean_query:
        return {"mode": "none", "suggestions": []}

    prefix_matches = engine.autocomplete(clean_query, limit=limit)
    if prefix_matches:
        return {"mode": "autocomplete", "suggestions": prefix_matches}

    corrections = autocorrect_word(clean_query, engine.vocabulary, max_distance=2, limit=limit)
    if corrections:
        return {"mode": "autocorrect", "suggestions": corrections}

    return {"mode": "none", "suggestions": []}
