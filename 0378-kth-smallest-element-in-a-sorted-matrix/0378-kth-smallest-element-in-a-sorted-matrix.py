class Solution:
    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
        nums = []

        for row in matrix:
            nums.extend(row)

        nums.sort()

        return nums[k - 1]