class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        res=0
        for i in range(len(nums)):
            mi,mx=nums[i],nums[i]
            for j in range(i+1,len(nums)):
                mi=min(mi,nums[j])
                mx=max(mx,nums[j])
                # print(mi,mx)
                res+=mx-mi
        return res