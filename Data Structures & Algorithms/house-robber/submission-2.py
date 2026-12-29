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

        # def recurse(li, i, memo):
        #     if len(li) > 3:
        #         if i+2 in memo:
        #             amt1 = memo[i+2]
        #         else:
        #             amt1 = recurse(li[i+2:], i+2, memo)
        #             memo[i+2] = amt1
                
        #         if i+3 in memo:
        #             amt2 = memo[i+3]
        #         else:
        #             amt2 = recurse(li[i+3:], i+3, memo)
        #             memo[i+3] = amt2

        #         return max(li[i] + amt1, nums[i+1] + amt2)
        #     elif len(nums) == 3:
        #         return max(nums[i] + nums[i+2], nums[i+1])
        #     elif len(nums) == 2:
        #         return max(nums[i], nums[i+1])
        #     else:
        #         return nums[i]
        

        # val = recurse(nums, i, memo)


        # if len(nums) > 3:
        #     val = max(nums[0] + self.rob(nums[2:]), nums[1] + self.rob(nums[3:]))
        # elif len(nums) == 3:
        #     val = max(nums[0] + nums[2], nums[1])
        # elif len(nums) == 2:
        #     val = max(nums[0], nums[1])
        # else:
        #     val = nums[0]

        # return val
        
        # i = house count, not index
        # i = len(nums)

        # dp(0) = 0
        # dp(1) = nums[0]

        # dp(i) = max(dp(i-1), dp(i-2) + nums[i-1])

        memo = {}

        def get_value(i, li):
            if i < 1:
                return 0
            elif i == 1:
                return li[0]
            else:
                if i in memo:
                    return memo[i]
                else:
                    val = max(get_value(i-1, li), get_value(i-2, li) + li[i-1])
                    memo[i] = val
                    return val
        
        return get_value(len(nums), nums)
        

            
        




        




        
    
        