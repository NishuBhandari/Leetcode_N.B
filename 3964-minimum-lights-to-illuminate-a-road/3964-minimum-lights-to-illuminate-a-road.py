class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i in range(n):
            if lights[i] > 0:
                l = max(0, i - lights[i])
                r = min(n - 1, i + lights[i])
                diff[l] += 1
                diff[r + 1] -= 1
        ans = 0
        cover = 0
        count = 0
        for i in range(n):
            cover += diff[i]
            if cover == 0:
                count += 1
            else:
                ans += (count + 2) // 3
                count = 0
        ans += (count + 2) // 3
        return ans