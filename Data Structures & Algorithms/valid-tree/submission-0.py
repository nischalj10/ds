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

        def dfs(element, adj_list, visited):
            if element in visited:
                return
            else:
                visited.add(element)
                for neighbor in adj_list[element]:
                    if neighbor in visited:
                        # there is a cycle
                        return
                    else:
                        # recurse
                        dfs(neighbor, adj_list, visited)
        

        visited = set()
        dfs(0, adj_list, visited)
        
        return len(visited) == n


