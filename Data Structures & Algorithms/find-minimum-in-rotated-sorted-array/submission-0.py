from collections import deque
import math

class Solution:
    def findMin(self, nums: List[int]) -> int:
        # min element in an array is the ask. 
        # we can heapify the array and return the min element of the heap.
        # heapify is O(logN)
        # heapq.heapify(nums)
        # return nums[0]

        # lets implement heapify from scratch

        # property of a min heap - a parent should be smaller than its children.
        # parent - i, child == 2*i + 1, 2*i +2

        #  nums = [3,4,5,6,1,2]

        # convert nums to a min heap

        queue = deque()

        queue.append(0)

        while(queue):
            i = queue.pop()
            curr = nums[i]
            
            # check if curr is bigger than its children

            if 2*i + 1 < len(nums):
                if nums[i] < nums[2*i + 1]:
                    # valid
                    queue.append(2*i+1)
                else:
                    nums[i] = nums[2*i+1]
                    nums[2*i + 1] = curr
                    queue.append(math.floor(i/2))
                    continue
            
            if 2*i + 2 < len(nums):
                if nums[i] < nums[2*i + 2]:
                    # valid
                    queue.append(2*i+2)
                else:
                    nums[i] = nums[2*i+2]
                    nums[2*i + 2] = curr
                    queue.append(math.floor(i/2))
                    continue
        
        print(nums)
        return nums[0]
            
                








