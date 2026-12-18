class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        hash_nums = {}
        starting_nums = []

        for i in range(len(nums)):
            hash_nums[nums[i]] = i

        for num in nums:
            # check if num - 1 is available anywhere in the hash. if not- it
            # can be a starting num
            if num-1 not in hash_nums:
                starting_nums.append(num)

        if starting_nums == []:
            return 0

        lengths = [] 

        for num in starting_nums:
            length = 1
            
            while True:
                if num+1 in hash_nums:
                    length +=1
                    num += 1
                else:
                    break
            
            lengths.append(length)
        
        lengths = sorted(lengths)

        return lengths[-1]



