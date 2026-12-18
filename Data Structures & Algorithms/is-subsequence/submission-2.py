class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        
        start = 0
        found = ""

        for i in range(len(s)):  
            print(f"si = {s[i]}")
            if start < len(t): 
                for j in range(start, len(t)):
                    if s[i] == t[j]:
                        found = found + s[i]
                        i += 1
                        start = j
                        break
            else:
                break
        print(f"found = {found}")
        return found == s
        