class Solution:
    def missingNumber(self, nums):
        # j=0
        for i in range(0,len(nums)):
            n=len(nums)
            expected=n*(n+1)//2
            actual=sum(nums)
            return expected - actual