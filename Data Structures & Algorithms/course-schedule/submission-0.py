class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # we need to do circular refrence/ cycle detection. it wont be possible to complete
        # if two courses both depend on each other.

        prerequisites_set = set()
        canFinish = True

        
        for preq in prerequisites:
            prerequisites_set.add((preq[0], preq[1]))

        for item in prerequisites_set:
            if (item[1], item[0]) in prerequisites_set:
                canFinish = False
                break
            else:
                continue
        
        return canFinish

        

        