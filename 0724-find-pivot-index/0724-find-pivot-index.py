class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        left=0
        total=sum(nums)
        # right=len(nums)-1
        # sum=0
        for i in range (len(nums)):
            right=total-left-nums[i]
            if left==right:
                return i
            left+=nums[i]
        return -1