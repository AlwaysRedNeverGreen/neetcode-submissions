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
            if l in letters:
                letters[l] += 1
            else:
                letters[l] = 1

        for l in t:
            if l in lettersB:
                lettersB[l] += 1
            else:
                lettersB[l] = 1
        
        if letters == lettersB:
            return True
        else:
            return False

        