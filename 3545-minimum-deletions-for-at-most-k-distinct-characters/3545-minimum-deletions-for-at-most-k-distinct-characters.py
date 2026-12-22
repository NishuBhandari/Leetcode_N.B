class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        for ch in s:
            if ch not in freq:
                freq[ch] = 1
            else:
                freq[ch] += 1

        counts = list(freq.values())

        if len(counts) <= k:
            return 0

        counts.sort()

        remove = len(counts) - k

        return sum(counts[:remove])