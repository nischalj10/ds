class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # we need to find the longest substring that has no repetitions

        # start from left with two pointers marking ends of a window. keep expanding
        # the window until we don't encounter a repeated character. then contract from
        # left until we have a valid window again.

        # keep a map all the while of each element in the window to make sure that we
        # can do O(1) lookups

        # O(N) because we are just walking the string

        # abcdc

        l = 0
        r = 0

        sub = set()
        max_len = 0

        while(r < len(s)):
            if s[r] in sub:
                # invalid window. contract until valid again
                while(s[l] != s[r]):
                    sub.remove(s[l])
                    l += 1
                l += 1 # increment to move past the repeated element
                # no need to pop as s[r] needs to still be in the set
            else:
                sub.add(s[r])

            max_len = max(max_len, r-l+1)
            r += 1
        
        return max_len
                
            
