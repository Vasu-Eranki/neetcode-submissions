class Solution:
    def numSubmatrixSumTarget(self, matrix: List[List[int]], target: int) -> int:
        if not matrix:
            return 0 
        ROWS = len(matrix)
        COLS = len(matrix[0])
        result = 0
        for top in range(ROWS):
            columns = [0]*COLS
            for bottom in range(top,ROWS):
                hashmap = {0:1}
                cumSum = 0
                for col in range(COLS):
                    columns[col]+=matrix[bottom][col]
                    cumSum+=columns[col]
                    result+=hashmap.get(cumSum-target,0)
                    hashmap[cumSum]=hashmap.get(cumSum,0)+1
        return result