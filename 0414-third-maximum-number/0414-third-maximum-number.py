class Solution:
    def thirdMax(self, nums):
        a=list(set(nums))
        a.sort(reverse=True)
        if len(a)>=3:
            return a[2]
        return a[0]
        
        