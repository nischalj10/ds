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
            # print(element)
            if element in visited:
                return False
            
            # add to visited
            visited.add(element)

            # walk each neighbor
            isValid = True

            for neighbor in adj_list[element]:
                if neighbor == prev:
                    # dont wanna do false cycle detection
                    continue
                else:
                    if neighbor in visited:
                        isValid = False
                        break
                    else:
                        dfs(neighbor, element)
            
            return isValid

        valid = dfs(0, -1)

        # print(visited)

        return valid and len(visited) == n


