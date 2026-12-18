class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:

        if s == t:
            return True
        elif len(s) > len(t):
            return False
        else:
            # loop through s - if we find the element add it to found. 
            start = 0
            found = ""
            for i in range(len(s)):  
                print(f"si = {s[i]}")
                print(f"start = {start}")

                for j in range(start, len(t)):
                    if s[i] == t[j]:
                        print(f"match {i}, {j}")
                        found = found + t[j]
                        start = j + 1
                        break
             
            print(f"found = {found}")
            
            return found == s
        