class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
    #   string1counter = Counter(s)
    #   string2counter = Counter(t)

    #   return string1counter == string2counter
        if len(s) !=len(t):
            return False
            
        count = {}

        for c in s:
            count[c] = 1 + count.get(c,0)
        for c in t:
            count[c] = count.get(c,0) - 1
        
        return all(v==0 for v in count.values())