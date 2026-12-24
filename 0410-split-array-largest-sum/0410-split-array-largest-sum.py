class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        left=max(nums)
        right=sum(nums)
        while left <right:
            mid=(left+right)//2
            total=0
            count=1
            for n in nums:
                if total+n > mid:
                    count+=1
                    total=0
                total+=n
            if count<=k:
                right=mid
            else:
                left=mid+1
        return left
        