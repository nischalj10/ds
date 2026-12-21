class Solution:
    
    def canReallyFinish(self, course, hash_map, visited):
        # print(f"course = {course}")

        # base case
        if course in visited:
            # print(f"VISITED")
            return False

        visited.add(course)

        if len(hash_map[course]) == 0:
            return True
        
        else:
            # print(f"deps = {hash_map[course]}")
            deps = hash_map[course]
            for dep in deps:
                return self.canReallyFinish(dep, hash_map, visited)

    
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # we need to do circular refrence/ cycle detection. it wont be possible to complete
        # if two courses both depend on each other or the graph forms a cycle

        hash_map = {i : [] for i in range(numCourses)}

        for preq in prerequisites:
            u,v = preq
            # v is needed for u
            hash_map[u].append(v)
        
        
        can_finish = True
        
        for i in hash_map:

            visited = set()
            can_finish = self.canReallyFinish(i, hash_map, visited)

            if can_finish:
                continue
            else:
                break
        
        return can_finish








        

        