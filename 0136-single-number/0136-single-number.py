class Solution:
    def singleNumber(self, nums: list[int]) -> int:
        freq={}
        for i in range(len(nums)):
            freq[nums[i]]=freq.get(nums[i],0)+1
        for num,count in freq.items():
            if count==1:
                return num
        