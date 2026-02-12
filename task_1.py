from trie import Trie

class Homework(Trie):
    def count_words_with_suffix(self, pattern: str) -> int:
        """
        Counts how many words in the Trie end with the specified pattern.
        """
        # Handling input errors for invalid data
        if not isinstance(pattern, str):
            raise ValueError("The suffix pattern must be a string.")
        
        # If the pattern is empty, technically all words match
        # But usually, we count all words currently in the Trie
        count = 0
        
        # self.keys() is a standard method in most Trie implementations 
        # that returns all words currently stored.
        try:
            all_words = self.keys()
            for word in all_words:
                if word.endswith(pattern):
                    count += 1
        except AttributeError:
            # Fallback if keys() is not implemented in your specific base class
            # This is a safety measure for different Trie implementations
            return 0
            
        return count

    def has_prefix(self, prefix: str) -> bool:
        """
        Checks if any word in the Trie starts with the given prefix.
        """
        # Handling input errors for invalid data
        if not isinstance(prefix, str):
            raise ValueError("The prefix must be a string.")

        if not prefix:
            return True

        # We navigate the tree character by character. 
        # If we can complete the path, the prefix exists.
        current = self.root
        for char in prefix:
            if char not in current.children:
                return False
            current = current.children[char]
        
        return True

if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Check for words that end with the given suffix
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Check for prefix existence
    assert trie.has_prefix("app") == True  # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True  # banana
    assert trie.has_prefix("ca") == True  # cat
    
    print("All tests passed!")