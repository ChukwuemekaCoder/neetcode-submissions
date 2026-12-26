class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hashset_s = {}
        hashset_t = {}

        if len(s) != len(t):
            return False
    
        for l in s:
            if l in hashset_s:
                hashset_s[l] += 1
            else:
                hashset_s[l] = 1 
        for l in t:
            if l in hashset_t:
                hashset_t[l] += 1
            else:
                hashset_t[l] = 1
        
        return hashset_s == hashset_t

            