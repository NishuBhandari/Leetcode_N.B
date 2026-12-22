class Solution:
    def shipWithinDays(self, weights: list[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)

        while left < right:
            mid = (left + right) // 2

            total = 0
            count = 1

            for w in weights:
                if total + w > mid:
                    count += 1
                    total = 0

                total += w

            if count <= days:
                right = mid
            else:
                left = mid + 1

        return left