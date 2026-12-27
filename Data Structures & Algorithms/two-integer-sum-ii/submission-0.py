class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # the naive solution would be to do sum of each element with every other element 
        # that would be O(N**2) solution.

        # if we have i, then we are trying to find target - i - that means we need to do O(1) lookups

        # convert to hash map - key is num, value will be array of 1 indexes 

        hash_map = {}

        for i, val in enumerate(numbers):
            if hash_map.get(val, None):
                hash_map[val].append(i+1)
            else:
                hash_map[val] = [i+1]

        # print(hash_map)

        for j, val in enumerate(numbers):
            if hash_map.get(target-val, None):
                # found it 
                if target - val == val and len(hash_map[val]) > 1:
                    return sorted(hash_map[val])
                else:
                    return sorted([hash_map[val][0], hash_map[target-val][0]])
            else:
                continue
        




