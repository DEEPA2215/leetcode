class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        current=[]
        result=[]
        used=[False]*len(nums) 
        def solve():
            if len(nums)==len(current):
                result.append(current.copy())
                return
            for i in range(len(nums)):
                if used[i]:
                    continue
                current.append(nums[i])
                used[i]=True
                solve()
                current.pop()
                used[i]=False
        solve()
        return result                
