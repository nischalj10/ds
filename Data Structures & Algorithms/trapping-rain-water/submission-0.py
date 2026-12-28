class Solution:
    def trap(self, height: List[int]) -> int:
        # water can only be trapped inside shallow heights - surrounded by 
        # height bigger than itself at some distace - upto the max area at the
        # lowest height 
        

        # start from left - walk the array until you find an element that has
        # height delta. water will be trapped in that pocket.
        # once the pocket closes (same or more height bar encountered) 
        #  left will start from right

        # end (0, end of list) can't hold water. 

        # if there is delta in the height - water can be trapped. 

        left = 0
        right = left + 1

        total_water = 0
        water_in_cavity = 0

        while(right < len(height)):
            if height[left] > height[right]:
                # water trapped
                water_in_cavity += height[left] - height[right]
                right += 1
            else:
                # cavity ends 
                total_water += water_in_cavity
                water_in_cavity = 0
                # move pointers
                left = right
                right = left + 1
        
        return total_water
                
        