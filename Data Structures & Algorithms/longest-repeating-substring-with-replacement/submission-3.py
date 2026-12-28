class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        # naive appraoch would be start at each character - go until the longest
        # possible length with replacements - and do this for every character

        # AAAABAAABBBBBBBBBB, k = 2

        # we use a window - keep extending it till we can with replacements. 
        # once replacesments are exhauseted, we fall back the left to the last 
        # different character which got replaced

        # for a character as the starting place - you can go right and mod
        # at most K characters. why not left? because you would have already
        # tried with K replacements while walking from left to right (except) 
        # when you are all the way at the end of the list and still have 
        # replacements available.

        # we can walk to the right - try to do

        left = 0
        right = 0
        max_len = 0

        replaced_indices = []
        replacements_left = k

        while(right < len(s)):
            if s[right] == s[left]:
                max_len = max(max_len, right - left + 1)
                # continue the window
                right += 1
            elif replacements_left:
                max_len = max(max_len, right - left + 1)
                # print(f"replaced {s[right]}")
                replacements_left -= 1
                replaced_indices.append(right)
                right += 1     
            else:
                # no replacements left, stop the window 
                if (len(replaced_indices) > 0):
                    # update left
                    left = replaced_indices[0]
                else:
                    left = right
                    
                # replenish
                replaced_indices = []
                replacements_left = k
                # restart at the new left
                right = left
        
        if replacements_left:
            length = min(right - left + replacements_left, len(s))
            max_len = max(max_len, length)
        
        return max_len



                