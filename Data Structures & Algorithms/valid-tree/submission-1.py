from collections import deque
class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # if a graph is a tree - it must not have any cycles. 

        # can't use topological sort and kahn's algo because the graph is undirected.

        # we can use bfs/ dfs and track a visited list. if in the current search you encounter a 
        # visited element - there is a cycle.

        adj_list = {i:[] for i in range(n)}

        for pair in edges:
            u,v = pair
            adj_list[u].append(v)
            adj_list[v].append(u)
        
        visited = set()

        def dfs(element, prev):
            if element in visited:
                return False
            
            # add to visited
            visited.add(element)

            # walk each neighbor
            for neighbor in adj_list[element]:
                if neighbor == prev:
                    # dont wanna do false cycle detection
                    continue
                else:
                    return dfs(neighbor, element)
            
            return True
        
        print(visited)


        return dfs(0, -1) and len(visited) == n


        # def dfs(element, adj_list, visited, queue):
        #     if element in visited:
        #         return
        #     else:
        #         visited.add(element)
        #         for neighbor in adj_list[element]:
        #             queue.append(neighbor)
        #         while(queue):
        #             popped = queue.pop()
        #             if popped in visited:
        #                 # there is a cycle
        #                 return
        #             else:
        #                 # recurse
        #                 dfs(popped, adj_list, visited, queue)
                
        

        # visited = set()
        # queue = deque()
        # dfs(0, adj_list, visited, queue)

        # print(visited)
        
        # return len(visited) == n


