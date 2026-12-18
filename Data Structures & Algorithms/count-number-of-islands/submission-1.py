from collections import deque

class Solution:

    def dfs(self, item, visited, grid):

        directions = [(1,0), (-1,0), (0,1), (0,-1)]
        r = len(grid)
        c = len(grid[0])
        
        # add to visited
        visited.add(item)

        # go deep in valid neighbors
        for d in directions:
            next_item = (item[0]+d[0], item[1]+d[1])

            if next_item[0] >= 0 and next_item[0] < r and next_item[1] >=0 and next_item[1] < c :
                if next_item in visited:
                    continue
                elif grid[next_item[0]][next_item[1]] == "0":
                    # water
                    continue
                else:
                    self.dfs(next_item, visited, grid)


    
    def numIslands(self, grid: List[List[str]]) -> int:
        
        num_islands = 0
        visited = set()

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == "0":
                    # water
                    continue
                elif (i,j) in visited:
                    continue
                else:
                    num_islands += 1
                    item = (i,j)
                    self.dfs(item, visited, grid)
        
        return num_islands
