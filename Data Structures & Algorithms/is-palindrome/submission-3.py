class Solution:
    def isPalindrome(self, s: str) -> bool:

        # if we reach the middle (until i <= len(s) - 1 - i)

        # abba
        # abcba

        # if s[i] == s[len(s) - i - 1] 

        skipped_chars = [" ", "?", ".", "/", "{", "}", "[", "]", ",", "'"]
        
        clean_s = [val.lower() for i, val in enumerate(s) if val.isalnum()]

        i = 0
        valid_palindrome = True

        while(i <= len(clean_s) - i - 1):
            if clean_s[i] == clean_s[len(clean_s) - i - 1]:
                i += 1
                continue
            else:
                valid_palindrome = False
                break
        
        return valid_palindrome
            
        