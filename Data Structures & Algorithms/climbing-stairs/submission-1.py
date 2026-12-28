import math

class Solution:
    def climbStairs(self, n: int) -> int:
        # n // 2 .ceil - min number of steps to be taken
        # n - max number of steps that can be taken.

        # p&c between n and n/2 .ceil

        # recursion

        # base case - n = 1 -> 1 way, n = 2 -> 2 ways

        nums = 0

        def num_ways(j, nums):
            if j == 1:
                nums += 1
                return nums
            elif j == 2:
                nums += 2
                return nums
            else:
                if j // 2 == 1:
                    nums = 1 + num_ways(j-1, nums)
                    return nums
                else:
                    nums = 2 + num_ways(j-2, nums)
                    return nums
        
        return num_ways(n, nums)

