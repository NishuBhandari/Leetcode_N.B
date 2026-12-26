class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        potions.sort()
        ans = []
        n = len(potions)

        for s in spells:
            left = 0
            right = n - 1

            while left <= right:
                mid = (left + right) // 2

                if s * potions[mid] >= success:
                    right = mid - 1
                else:
                    left = mid + 1

            ans.append(n - left)

        return ans