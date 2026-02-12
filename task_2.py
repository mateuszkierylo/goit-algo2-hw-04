from trie import Trie

class LongestCommonWord(Trie):
    def find_longest_common_word(self, strings) -> str:
        # 1. Handle invalid input data and empty arrays
        if not isinstance(strings, list) or not strings:
            return ""
        
        # Basic validation for elements and handling the empty string case
        for s in strings:
            if not isinstance(s, str):
                return ""
            if not s: # If any word is empty, the common prefix is empty
                return ""

        # 2. Reset/Initialize the Trie with the new strings
        # (Assuming the base Trie allows clear or we just use a fresh instance)
        # We use a dummy value (like 0) because we only care about the keys
        for word in strings:
            self.put(word, 0)

        # 3. Traverse the Trie to find the common prefix
        current = self.root
        prefix = ""
        
        # The longest common prefix exists only as long as:
        # - The current node has exactly one child
        # - We haven't reached the end of one of the words (current.value is None)
        while current and len(current.children) == 1:
            # Check if the root itself marks the end of a word (e.g., if "" was inserted)
            # Or if the node we are at is already the end of a word.
            if current.value is not None:
                break
                
            # Get the only child
            char, next_node = list(current.children.items())[0]
            
            # Move to the child
            prefix += char
            current = next_node
            
            # If the node we just moved to is the end of a word, 
            # we must stop; we can't have a common prefix longer than the shortest word.
            if current.value is not None:
                break
        
        return prefix

if __name__ == "__main__":
    # Test cases
    trie = LongestCommonWord()
    strings = ["flower", "flow", "flight"]
    assert trie.find_longest_common_word(strings) == "fl"

    trie = LongestCommonWord()
    strings = ["interspecies", "interstellar", "interstate"]
    assert trie.find_longest_common_word(strings) == "inters"

    trie = LongestCommonWord()
    strings = ["dog", "racecar", "car"]
    assert trie.find_longest_common_word(strings) == ""
    
    print("All LCP tests passed!")