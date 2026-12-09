class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if not grid:
            return -1 
        if grid[0][0] or grid[-1][-1]:
            return -1
        N = len(grid)
        if N==1:
            return 1
        directions = [(0,1),(0,-1),(1,0),(-1,0),(1,1),(1,-1),(-1,1),(-1,-1)]
        result = 2

        start = -1
        end = -2 
        q1 = deque([(0,0)])
        q2 = deque([(N-1,N-1)])
        grid[0][0]=start
        grid[-1][-1]=end
        while(q1 or q2):
            length = len(q1)
            for _ in range(length):
                x,y = q1.popleft()
                for d_x,d_y in directions:
                    delta_x = x+d_x
                    delta_y = y+d_y
                    if delta_x>=0 and delta_x<N and delta_y>=0 and delta_y<N:
                        if grid[delta_x][delta_y]==end:
                            return result
                        if grid[delta_x][delta_y]==0:
                            grid[delta_x][delta_y]=start
                            q1.append((delta_x,delta_y))  
                
            start,end = end,start
            q1,q2 = q2,q1
            result+=1
        return -1