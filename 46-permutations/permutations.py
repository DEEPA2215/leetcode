class Solution:
    def permute(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        def  solve(temp):
            if len(temp)==len(nums):
                ans.append(temp.copy())
                return
            for i in range(len(nums)):
                if nums[i] not in temp:
                    temp.append(nums[i])
                    solve(temp)
                    temp.pop()
        solve([])
        return ans