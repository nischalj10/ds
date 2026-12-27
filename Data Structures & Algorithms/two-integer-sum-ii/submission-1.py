class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        # we can't use a hash map to look up target - val because that would use 
        # O(N) extra space.since this is a sorted arr, we can use two pointers -
        # 0 and len(numbers) - 1 , and move them towards one another until they
        # meet. if they meet - no valid solution, otherwiser return left + 1, 
        # right + 1

        left = 0
        right = len(numbers) - 1

        while(left != right):
            if numbers[left] + numbers[right] == target:
                return [left+1, right+1]
            elif numbers[left] + numbers[right] > target:
                # too big
                right -= 1
            else:
                # too small
                left += 1

        