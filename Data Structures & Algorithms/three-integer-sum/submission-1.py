class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # naive solution is n cube complexity so we are obviously not doing it
        # then we know that for a triplet -> 1 + 2 = -3
        # one could be we check for all unique numbers in nums and then run two
        # pointers for each number , that would be n square solution.
        # since len(nums) == 3000 - n square is acceptable. 

        # we should sort nums - nlogn

        nums.sort()
        print(nums)

        # just go through each element - no need for hash map and check if 
        # left+right can lead to that number

        response = []

        for i, val in enumerate(nums):
            left = 0
            right = len(nums) - 1

            while(left != right):
                if left == i:
                    left += 1
                    continue
                if right == i:
                    right -= 1
                    continue
                
                if nums[left] + nums[right] == -1 * val:
                    # target found
                    triplet = [nums[left], nums[right], val]
                    triplet.sort()
                    # print(f"adding triplets {triplet}")
                    if triplet not in response:
                        response.append(triplet)
                    left += 1
                elif nums[left] + nums[right] > -1 * val:
                    right -= 1
                else:
                    left += 1
            
        
        return response

            



        



