class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res,sol = [],[]
        n = len(candidates)
        # def backtrack(i,total):
        #     if total == target:
        #         res.append(sol[:])
        #         return
        #     if i >= n or total > target:
        #         return
        #     for j in range(i,n):
        #         if candidates[j] >target - total :
        #                 break
        #         if j>i  and candidates[j] == candidates[j-1]:
        #             continue
        #         sol.append(candidates[j])
        #         backtrack(j+1,total+candidates[j])
        #         sol.pop()
        # backtrack(0,0)
        # return res

        def backtrack(i,total):
            if total == target:
                res.append(sol[:])
                return
            if i >= n or total > target:
                return
            # Include candidates [i]
            sol.append(candidates[i])
            backtrack(i+1,total+candidates[i])
            sol.pop()
            #  Skip candidates [i]
            while i < n-1 and candidates[i] == candidates[i+1]:
                i+=1
            backtrack(i+1,total)

        backtrack(0,0)
        return res