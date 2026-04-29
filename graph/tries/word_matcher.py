"""
Given a paragraph, pre-process it into a Trie.

Then given word as an input, return true or false if it's in the paragraph
"""

# Trie 
# -- fast string search ? how much fast O(l)
# -- prefix queries


class Node():
    def __init__(self, val=None):
        self.val = val
        self.children = {} # char -> TrieNode
        self.is_end = False
    
class Trie():
    def __init__(self):
        self.root = Node() # dummy Node

    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = Node(char)
            node = node.children[char]
        node.is_end = True
    

    def search(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        
        return node.is_end

    
    def get_results(self, prefix, node):

        results = []
        
        def dfs(node, path):
            # BASE CASE - RESULT
            if node.is_end:
                results.append(prefix + "".join(path))

            # try all choices
            for childChar, childNode in node.children.items():
                path.append(childChar) # CHOOSE 
                dfs(childNode, path) # EXPLORE 
                path.pop() # UNCHOOSE


        dfs(node, []) # START WITH EMPTY
        
        return results

    

    def starts_with(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        
        return True

    def autocomplete(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]

        return self.get_results(prefix, node)



text = (
    "In the world of computer science, many data structures exist to optimize "
    "the efficiency of storing and searching for words. One such data structure, "
    "the Trie, is particularly effective for prefix-based searching, as it allows "
    "quick insertion and lookup of strings. Whether you're building a search engine, "
    "a spell checker, or a word game, Tries are a useful tool. In modern computing, "
    "algorithms powered by these structures enable autocomplete features and ensure "
    "rapid feedback for user queries. Understanding how to implement and utilize a Trie "
    "can greatly enhance your ability to manage large collections of text efficiently."
)



def pre_process(trie, text):
    words = text.split()
    for word in words:
        trie.insert(word)


if __name__ == "__main__":
    trie = Trie()
    pre_process(trie, text)
    print(trie.search("the"))
    print(trie.starts_with("lmao"))
    print(trie.autocomplete("Under"))
    print(trie.autocomplete("eff"))

