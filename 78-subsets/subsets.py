class Solution:
    def subsets(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        for i in range(2**len(nums)):
            temp=[]
            for j in range(len(nums)):
                if i&(1<<j):
                    temp.append(nums[j])
            ans.append(temp)
        return ans 
        