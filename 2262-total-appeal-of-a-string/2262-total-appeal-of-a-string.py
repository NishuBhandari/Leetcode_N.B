class Solution:
    def appealSum(self, s: str) -> int:
        last = []

        for _ in range(26):
            last.append(-1)

        total = 0
        curr = 0

        for i in range(len(s)):
            x = ord(s[i]) - ord('a')

            curr += i - last[x]
            total += curr

            last[x] = i

        return total