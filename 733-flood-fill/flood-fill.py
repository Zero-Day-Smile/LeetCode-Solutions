class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        oldcolor=image[sr][sc]
        if oldcolor==color:
            return image
        def dfs(r,c):
            if r<0 or r>=len(image):
                return
            if c<0 or c>=len(image[0]):
                return
            if image[r][c]!=oldcolor:
                return 
            image[r][c]=color
            dfs(r-1,c)
            dfs(r+1,c)
            dfs(r,c-1)
            dfs(r,c+1)
        dfs(sr,sc)
        return image


