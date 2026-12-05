class Solution:
    def majorityElement(self, nums):
        count = 0
        j = 0

        for i in nums:
            if count == 0:
                j = i

            if i == j:
                count += 1
            else:
                count -= 1

        return j