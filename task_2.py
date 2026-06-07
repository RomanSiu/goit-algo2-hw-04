class TrieNode:
    def __init__(self):
        self.children = {}
        self.value = None
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def put(self, key: str, value):
        node = self.root
        for char in key:
            if char not in node.children:
                node.children[char] = TrieNode()
            node = node.children[char]
        node.is_end = True
        node.value = value

    def get(self, key: str):
        node = self.root
        for char in key:
            if char not in node.children:
                return None
            node = node.children[char]
        return node.value if node.is_end else None

    def _collect_all_words(self, node, current_word, words):
        if node.is_end:
            words.append(current_word)
        for char, child in node.children.items():
            self._collect_all_words(child, current_word + char, words)


class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        if not isinstance(pattern, str):
            raise TypeError("Pattern must be a string")
        if not pattern:
            raise ValueError("Pattern cannot be empty")

        words = []
        self._collect_all_words(self.root, "", words)
        return sum(1 for word in words if word.endswith(pattern))

    def has_prefix(self, prefix) -> bool:
        if not isinstance(prefix, str):
            raise TypeError("Prefix must be a string")
        if not prefix:
            raise ValueError("Prefix cannot be empty")

        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True


if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    assert trie.count_words_with_suffix("e") == 1, "Expected 1 for 'e'"
    assert trie.count_words_with_suffix("ion") == 1, "Expected 1 for 'ion'"
    assert trie.count_words_with_suffix("a") == 1, "Expected 1 for 'a'"
    assert trie.count_words_with_suffix("at") == 1, "Expected 1 for 'at'"

    assert trie.has_prefix("app") == True
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True
    assert trie.has_prefix("ca") == True

    try:
        trie.count_words_with_suffix(123)
    except TypeError as e:
        print(f"TypeError caught: {e}")

    try:
        trie.has_prefix("")
    except ValueError as e:
        print(f"ValueError caught: {e}")

    print("All assertions passed!")

    trie2 = Homework()
    trie2.put("Apple", 0)
    trie2.put("apple", 1)
    assert trie2.count_words_with_suffix("e") == 2
    assert trie2.has_prefix("App") == True
    assert trie2.has_prefix("app") == True
    assert trie2.has_prefix("APP") == False
    print("Case sensitivity tests passed!")