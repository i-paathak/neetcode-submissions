class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!=len(t):
            return False
        
        d = dict()
        for i in range(len(s)):
            d[s[i]] = 1 + d.get(s[i], 0)
            d[t[i]] = d.get(t[i], 0) - 1

        for v in d:
            if d[v] != 0:
                return False
        return True        