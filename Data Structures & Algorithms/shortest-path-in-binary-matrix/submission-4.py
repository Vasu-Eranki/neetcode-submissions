class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1
        if grid[0][0] or grid[- 1][- 1]:
            return -1
        directions = [(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
        visited = set()
        steps = 0 
        starting_coords = (0,0)
        queue = [starting_coords]
        visited.add(starting_coords)
        ROWS = len(grid)
        end_coords = (ROWS-1,ROWS-1)
        while(queue):
            length = len(queue)
            for _ in range(length):
                x,y = queue.pop(0)
                if x==ROWS-1 and y==ROWS-1:
                    return steps+1
                for d_x,d_y in directions:
                    delta_x = x+d_x
                    delta_y =y+d_y 
                    if delta_x>=0 and delta_x<ROWS and delta_y>=0 and delta_y<ROWS:
                        if (delta_x,delta_y) not in visited:
                            if grid[delta_x][delta_y]!=1:
                                visited.add((delta_x,delta_y))
                                queue.append((delta_x,delta_y))
            steps+=1
        return -1
        