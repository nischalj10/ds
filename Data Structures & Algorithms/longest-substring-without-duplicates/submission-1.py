class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # navie solution is to do O(N*K) where K is the number of unique 
        # characters in worst case or length of the biggest substring

        # we can use a hash map to keep the characters in substrings and do O(1)
        # lookups

        # "dvdf"

        max_len = 0
        sub_map = {}
        left = 0
        right = 0

        # for i,val in enumerate(s):
        #     if sub_map.get(val, None):
        #         # character present in substring
        #         max_len = max(max_len, len(sub_map))
        #         sub_map = {}
        #         sub_map[val] = 1
        #     else:
        #         # character not present 
        #         sub_map[val] = 1
        #         max_len = max(max_len, len(sub_map))

        while(right < len(s)):
            if sub_map.get(s[right], None):
                # current ch in present in substring already. move the window
                left += 1
                right = left
                sub_map = {}
                # no need to add to hash map as its already present.
                # there wont be duplicates because 1. its a hash map, 2. its 
                # always the left most character
                
            else:
                # extend the window and move right 
                sub_map[s[right]] = 1
                max_len = max(max_len, right-left + 1)
                right += 1

        return max_len
        