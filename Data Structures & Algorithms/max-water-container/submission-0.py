class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # naive approach would be to check area of each element with every other 
        # element - making it O(N**2)

        # area = len * width

        # start at max width - and see what happens when you go in. 
        # at every point, go in towards the one with bigger height - so that you 
        # are always maximising the max area at that width

        # min width wasn't working because starting from center/ any end might 
        # lead to missing out cases

        left = 0
        right = len(heights) - 1

        max_area = 0

        while(left != right):
            area = (right-left) * min(heights[left], heights[right])
            max_area = area if area > max_area else max_area

            # we have to drecrement width. check the next element on both right
            # and left. since area will be max from whichever one is bigger, the 
            # pointer will shift to the bigger one
            if heights[left+1] > heights[right -1]:
                left += 1
            else:
                right -= 1
        
        return max_area


        