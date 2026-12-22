from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # adj list - so that we can walk the graph
        # for each course - how many prereq are here

        adj_list = {i : [] for i in range(numCourses)}
        num_deps = {i : 0 for i in range(numCourses)}

        for prereq in prerequisites:
            u,v = prereq
            # v is a prereq of u
            num_deps[u] += 1
            adj_list[v].append(u)

        # print(f"num_deps = {num_deps}")
        # print(f"adj_list= {adj_list}")
        

        queue = deque()
        order = []
        visited = set()

        # init with all courses that have zero dependencies
        current_round = []
        for key in num_deps:
            if num_deps[key] == 0:
                current_round.append(key)

        queue.append(current_round)
        # print(f"init queue = {queue}")
        
        while(queue):
            # pop off all the elements in this cycle, decrement and course with that element in its
            # adj list and then check again for newly zeroed elements and add them to queue 

            popped = queue.pop()
            # print(f"popped = {popped}")
            current_round = []

            for course in popped:
                order.append(course)
                visited.add(course)
                # print(f"neighbors ={adj_list[course]}")

                for neighbor in adj_list[course]:
                    if neighbor not in visited:
                        num_deps[neighbor] -= 1
                        if num_deps[neighbor] == 0:
                            current_round.append(neighbor)
                    else:
                        continue

            if len(current_round) == 0:
                break
            else:
                queue.append(current_round)

        if len(order) < numCourses:
            return []
        else:
            return order
        
            

            


        

        