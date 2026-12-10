class Solution:
    # def hasDuplicate(self, nums: List[int]) -> bool:
    #     # iterate the list and check the current number 
    #     # against every number that comes in front of it

    #     i = 0
    #     match_found = None

    #     for i in range(len(nums)):
    #         j = i+1
    #         while j < len(nums):
    #             if nums[i] == nums[j]:
    #                 match_found = bool(True)
    #                 return match_found
    #             else :
    #                 j += 1
    #                 continue

    #     if not match_found :
    #         return bool(False)

    def hasDuplicate(self, nums: List(int)) -> bool:
        nums_set = set(nums)
        print(f"set: {nums_set}")

        if len(nums_set) < len(nums):
            return True
        else:
            return False

        


            
        