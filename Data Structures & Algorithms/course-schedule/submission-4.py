from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # cycle detection problem & toplogical sort.

        # make adj list from prereq list. then walk the graph using adj list, have a queue that 
        # keep tracks of every course that has zero deps left and then adds them to order. 

        # if queue finishes but len of order < numCourses - there is a cycle somewhere. otherwisee
        # return true

        adj_list = {i : [] for i in range(numCourses)} # init with empty list for each course
        dep_list = {i : 0 for i in range(numCourses)} # init with 0 deps for each course

        for pair in prerequisites:
            # v is dep for u
            u,v = pair
            
            # add 1 to deps of u
            dep_list[u] += 1

            # can walk from v to u
            adj_list[v].append(u) 
        
        queue = deque()

        # init the queue with all zero dep courses
        for c in dep_list:
            if dep_list[c] == 0:
                queue.append(c)
        
        # list of possible order in which course can be taken
        order = []
        
        # walk the queue
        while(queue):
            popped = queue.pop()
            # add to order
            order.append(popped)

            # remove as dep from any neighbors as its popped now
            for neighbor in adj_list[popped]:
                # dec the num_deps of neighbor by 1
                dep_list[neighbor] -= 1
                if dep_list[neighbor] == 0:
                    # newly dep free neighbor unlocked
                    queue.append(neighbor)
        
        return len(order) == numCourses

        



        