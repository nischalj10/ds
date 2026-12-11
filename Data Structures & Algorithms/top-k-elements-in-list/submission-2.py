class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # we will create a map of all the numbers - add store the number of times 
        # that key appears in the value. one pass over the map at O(N) will help us
        # find the top k

        my_map = {}
        for num in nums:
            if num in my_map:
                my_map[num] += 1
            else: 
                my_map[num] = 1
        my_map_sorted_by_value = dict(sorted(my_map.items(), key = lambda item :  item[1], reverse=True))

        top_k_list = list(my_map_sorted_by_value.keys())

        return top_k_list[:k]

        



        