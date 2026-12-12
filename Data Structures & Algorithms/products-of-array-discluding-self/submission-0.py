class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # can i build a 2d matrix? 
        # n X n-1 - and in n time - just multiple an entire column

        zeros_index = []
        complete_product = 1
        all_zero = False
        output = []

        for i in range(len(nums)):
            if nums[i] == 0 :
                zeros_index.append(i)
                if len(zeros_index) > 1:
                    all_zero = True
                    print("ALL ZERO")
                    break
                else :
                    continue
            else :
                complete_product *= nums[i]
                continue
        
        if all_zero == True:
            output = [0 for num in nums]
            return output
        else :
            for j in range(len(nums)):
                if len(zeros_index) == 0:
                    output.append(int(complete_product / nums[j]))
                elif j == zeros_index[0]:
                    output.append(int(complete_product))
                else:
                    output.append(0)
            
            return output

        


        
        
        