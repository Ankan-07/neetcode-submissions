class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        path=""
        ans=[]
        def dfs(open,close,path):
            if open==n and close==n:
                ans.append(path)
                return
            if open<n:
                path+='('
                dfs(open+1,close,path)
                path = path[:-1]
            if close<open:
                path+=')'
                dfs(open,close+1,path)
                path=path[:-1]
        dfs(0,0,path)
        return ans
