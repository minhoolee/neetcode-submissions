
class TrieNode:
    def __init__(self):
        self.nodes: Dict[str, TrieNode] = {}
        self.is_terminal = False

class WordDictionary:

    def __init__(self):
        
        self.root = TrieNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for c in word:
            if c not in curr.nodes:
                curr.nodes[c] = TrieNode()
            curr = curr.nodes[c]
        curr.is_terminal = True
    
    def _search(self, curr_root: TrieNode, word: str) -> bool:
        for i, c in enumerate(word):
            if c == '.':
                for v in curr_root.nodes.values():
                    if self._search(v, word[i + 1:]):
                        return True
            if c not in curr_root.nodes:
                return False
            curr_root = curr_root.nodes[c]
        return curr_root.is_terminal

    def search(self, word: str) -> bool:
        return self._search(self.root, word)

        
