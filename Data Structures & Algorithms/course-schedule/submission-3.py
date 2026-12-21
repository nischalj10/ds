class Solution:
    
    def canReallyFinish(self, course, hash_map, visited):

        # base case
        if course in visited:
            # print(f"VISITED")
            return False

        visited.add(course)

        if len(hash_map[course]) == 0:
            # print(f"leaf node")
            return True
        
        else:
            # print(f"deps = {hash_map[course]}, visited = {visited}")
            deps = hash_map[course]
            can_dep_finish = True
            for dep in deps:
                # print(f"dfs for {dep}")
                can_dep_finish = self.canReallyFinish(dep, hash_map, visited)
                if can_dep_finish:
                    continue
                else:
                    return False
            
            return can_dep_finish
             

    
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # we need to do circular refrence/ cycle detection. it wont be possible to complete
        # if two courses both depend on each other or the graph forms a cycle

        hash_map = {i : [] for i in range(numCourses)}

        for preq in prerequisites:
            u,v = preq
            # v is needed for u
            hash_map[u].append(v)
        
        print(hash_map)
        
        can_finish = True
        
        for i in hash_map:

            visited = set()
            # print(f"course = {i}")
            can_finish = self.canReallyFinish(i, hash_map, visited)

            if can_finish:
                continue
            else:
                break
        
        return can_finish








        

        