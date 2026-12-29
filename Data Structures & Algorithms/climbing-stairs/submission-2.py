import math

class Solution:
    def climbStairs(self, n: int) -> int:
        # n // 2 .ceil - min number of steps to be taken
        # n - max number of steps that can be taken.

        # valid combinations of steps between n and n/2 .ceil

        # recursion 

        # base case - n = 1 -> 1 way, n = 2 -> 2 ways

        # nums = 0

        # def num_ways(j, nums):
        #     if j == 1:
        #         return 1
        #     elif j == 2:
        #         return 2
        #     else:
        #         if j // 2 == 1:
        #             nums = 1 + num_ways(j-1, nums)
        #             return nums
        #         else:
        #             nums = 2 + num_ways(j-2, nums)
        #             return nums
        
        # return num_ways(n, nums)

        # at each step - can take 1 or 2 step ahead. check if that leads to
        # reaching n. if not - increment the number and then go ahead

        # reaching n steps == (reaching n-2 steps + 2) + (reaching n-1 steps + 1)

        # num_ways = 0

        # def recurse(j, num_ways):
        #     if j == 1:
        #         return 1
        #     elif j == 2:
        #         return 2
        #     else:
        #         num_ways = 2 + recurse(j-2, num_ways) + 1 + recurse(j-1, num_ways)


        # n is number of steps
        # we can take 1 step and reach n from n-1 for 2 steps from n-2. there can be no other way
        # total ways to reach n = total ways to reach n-1 + total ways to reach n-2

        # dp(i) = dp(i-1) + dp(i-2)

        # naive approach is to take a choice 1 step or 2 step at each point until you reach n
        # that is 2^n evaluations

        # dp(0) = 1
        # dp(1) = 1

        memo = {}

        def get_ways(i):
            if i <=1:
                return 1
            else:
                if i in memo:
                    return memo[i]
                else:
                    val = get_ways(i-1) + get_ways(i-2)
                    memo[i] = val
                    return val
        
        return get_ways(n)






            

