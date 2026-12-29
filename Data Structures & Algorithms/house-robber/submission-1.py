class Solution:
    def rob(self, nums: List[int]) -> int:
        # not just sum of all odd/ even - because there might be a big house
        # for which you may want to skip your order and get it in. 

        # assume you rob house i, then we can't rob house i+-1. but we can 
        # then run the same problem in the remaining array. 

        # i = 0 -> what will you do in nums[2:n]?
        # i = 1 -> what will you do in nums[3:n]?

        # nums = [2,9] , [1], [1,4,3]

        # what will you do in case of the last one/ two remaining elements?
        # pick the higher one - simple. 

        # rob(nums) = max(nums[0] + rob(nums[2:n], nums[1] + rob[3:n])

        # max_amt = 0
        # memo = {}
        # i = 0

        val = 0



        if len(nums) > 3:
            val = max(nums[0] + self.rob(nums[2:]), nums[1] + self.rob(nums[3:]))
        elif len(nums) == 3:
            val = max(nums[0] + nums[2], nums[1])
        elif len(nums) == 2:
            val = max(nums[0], nums[1])
        else:
            val = nums[0]

        return val
        


        




        
    
        