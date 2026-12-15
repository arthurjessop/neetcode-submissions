from collections import Counter

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        def hashmap(string):
            map = {}
            for l in string:
                map[l] = map.get(l, 0) + 1
            return map
        
        return hashmap(s) == hashmap(t)