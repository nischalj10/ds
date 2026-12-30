class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # binary search

        l = 0
        r = len(nums) - 1

        while(l <= r):
            mid = (l+r) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                # target in right half
                l = mid + 1
                continue
            else:
                # target less than mid
                r = mid - 1
                continue
        
        return -1
            
