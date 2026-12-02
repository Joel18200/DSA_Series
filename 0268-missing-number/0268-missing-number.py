class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        n=len(nums)
        original=n*(n+1)//2
        total=0
        for i in range(len(nums)):
            total+=nums[i]
        return original-total
        