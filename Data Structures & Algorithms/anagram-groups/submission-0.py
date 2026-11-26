class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for word in strs:
            #1. sort letters of word and turn into a string key
            key = "".join(sorted(word))
            #2. If key isn't in dictionary, set its values to []
            if key not in groups:
                groups[key] = []
            
            #3. Append the original word to that key's list
            groups[key].append(word)
        return list(groups.values())