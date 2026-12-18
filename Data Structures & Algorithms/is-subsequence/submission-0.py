class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        
        start = 0
        found = ""

        for i in range(len(s)):  
            print(f"si = {s[i]}")
            for j in range(start, len(t)):
                if s[i] == t[j]:
                    found = found + s[i]
                    i += 1
                    start = j
                    break
        
        return found == s
        