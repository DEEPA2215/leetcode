class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:
        ans=[]
        for i in nums1:
            result=-1
            for j in range(len(nums2)):
                if i==nums2[j]:
                    for k in range(j+1,len(nums2)):
                        if nums2[j]<nums2[k]:
                            result=nums2[k]
                            break
                    break
            ans.append(result)
        return ans  