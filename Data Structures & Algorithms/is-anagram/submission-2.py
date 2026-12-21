class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        """s = sorted(s)
        t = sorted(t)

        if s == t:
            return True
        else:
            return False"""

        letters = {}
        lettersB = {}
        
        for l in s:
            letters[l] = letters.get(l,0) + 1

        for l in t:
            lettersB[l] = lettersB.get(l,0) + 1
        
        if letters == lettersB:
            return True
        else:
            return False

        