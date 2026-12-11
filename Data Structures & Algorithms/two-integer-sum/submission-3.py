class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create a hash map of each num and its index in nums.
        # we then iterate over nums - and check if there's any 
        # target - num value in the hash table - and then we return its
        # index

        #hash map
        my_map = {}

        for i in range(len(nums)):
            my_map[hash(nums[i])] = i

        #iterate over list to see if sum matches target
        first_index = None
        pair_index = None

        for j in range(len(nums)):
            pair_num = target - nums[j]
            if my_map.get(hash(pair_num), 0):
                if my_map.get(hash(pair_num)) == j:
                    continue
                else:
                    first_index = j
                    pair_index = my_map.get(hash(pair_num))
                    break
            else:
                continue
        
        return [first_index,pair_index]

                
