class Solution:
    def findClosestElements(self, arr: list[int], k: int, x: int) -> list[int]:
        arr.sort(key=lambda n: abs(n - x))
        ans = arr[:k]
        ans.sort()
        return ans