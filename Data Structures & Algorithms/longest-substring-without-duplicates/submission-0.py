class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # navie solution is to do O(N*K) where K is the number of unique 
        # characters in worst case or length of the biggest substring

        # we can use a hash map to keep the characters in substrings and do O(1)
        # lookups

        max_len = 0

        sub_map = {}

        for i,val in enumerate(s):
            if sub_map.get(val, None):
                # character present in substring
                max_len = max(max_len, len(sub_map))
                sub_map = {}
                sub_map[val] = 1
            else:
                # character not present 
                sub_map[val] = 1
                max_len = max(max_len, len(sub_map))
        
        return max_len
        