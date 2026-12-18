class Solution:

    def dfs(self, pos, heights, visited, dfs_list):

        visited.add(pos)
        
        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        rows = len(heights)
        cols = len(heights[0])

        for d in directions:
            next_pos = (pos[0]+d[0], pos[1]+d[1])

            # check if next pos is valid. if valid AND if it is less than
            # the current height - add it to adj list  and go deep

            if  next_pos[0] >= 0 and next_pos[0] < rows and next_pos[1] >= 0 and next_pos[1] < cols:
                if heights[pos[0]][pos[1]] >= heights[next_pos[0]][next_pos[1]]:
                    # water can travel via this neighbor
                    if next_pos in visited:
                        continue
                    else: 
                        dfs_list.append(next_pos)
                        self.dfs(next_pos, heights, visited, dfs_list)



    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # either the cell directly touches both oceans or it is connected to
        # the oceans via one or multiple pathways from lower/ same height 
        # cells.
        # we need to run dfs on each cell - checking if any of its correct 
        # neighbors or itself touch one or both oceans. 

        reaches_ocean = []
        adj_list = {}
        
        rows = len(heights)
        cols = len(heights[0])

        for i in range(rows):
            for j in range(cols):
                dfs_list = []
                visited = set()
                self.dfs((i,j), heights, visited, dfs_list)
                adj_list[(i,j)] = dfs_list
        
        # now we have an adj_list of all valid neighbors. we need to check
        # if the element AND any one of its neighbors

        for i in range(rows):
            for j in range(cols):
                candidates = [(i,j)]
                reachable_neighbors = adj_list[(i,j)]
                candidates = candidates + reachable_neighbors

                pacific_reached = 0
                atlantic_reached = 0

                for candidate in candidates:
                    # print(f"candidate = {candidate}")
                    if candidate[0] == 0 or candidate[1] == 0:
                        pacific_reached = 1
                    if candidate[0] == rows - 1 or candidate[1] == cols-1:
                        atlantic_reached = 1
                
                if pacific_reached and atlantic_reached:
                    pos_arr = [i,j]
                    reaches_ocean.append(pos_arr)

        return reaches_ocean




