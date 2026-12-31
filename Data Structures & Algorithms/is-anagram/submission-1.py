from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        if len(s) != len(t):
            return False
        
        hashmap = defaultdict(int)

        for char in s:
            hashmap[char]+=1
        
        for char in t:
            hashmap[char]-=1

        for i in hashmap.values():
            if i !=0:
                return False
        
        return True
            
