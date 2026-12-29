class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # loop over n. do dfs for every element that is not yet visited. increment 
        # count each time initating a new dfs

        adj_list = {i:[] for i in range(n)}

        for u,v in edges:
            adj_list[u].append(v)
            adj_list[v].append(u)

        visited = set()

        # dfs on undirected graph so that we dont end up winding in a circle.
        # a component might have cycles within it

        def dfs(element):
            if element in visited:
                return

            visited.add(element)

            for neighbor in adj_list[element]:
                if neighbor in visited:
                    continue
                else:
                    dfs(neighbor)
            
            return
        
        counter = 0

        for i in range(n):
            
            if i in visited:
                continue
            
            counter += 1
            dfs(i)

        return counter

            
        