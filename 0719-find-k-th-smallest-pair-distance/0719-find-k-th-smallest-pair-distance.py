class Solution:
    def smallestDistancePair(self, nums: list[int], k: int) -> int:
        nums.sort()

        left = 0
        right = nums[-1] - nums[0]

        while left < right:
            mid = (left + right) // 2

            count = 0
            i = 0

            for j in range(len(nums)):
                while nums[j] - nums[i] > mid:
                    i += 1

                count += j - i

            if count < k:
                left = mid + 1
            else:
                right = mid

        return left