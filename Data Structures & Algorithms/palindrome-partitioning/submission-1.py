class Solution:
    def partition(self, s: str) -> List[List[str]]:
        res,sol = [],[]

        def dfs(i):
            if i >= len(s):
                res.append(sol[:])
            for j in range(i,len(s)):
                if self.is_Pali(s,i,j):
                    sol.append(s[i:j+1])
                    dfs(j+1)
                    sol.pop()
        dfs(0)
        return res
    
    def is_Pali(self,s,l,r):
            while l<r:
                if s[l] != s[r]:
                    return False
                l+=1
                r-=1
            return True
