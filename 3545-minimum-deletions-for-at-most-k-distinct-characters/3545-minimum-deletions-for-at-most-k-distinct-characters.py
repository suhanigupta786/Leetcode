class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = {}

        for ch in s:
            if ch not in freq:
                freq[ch] = 0
            freq[ch] += 1

        counts = list(freq.values())
        counts.sort()

        remove = len(counts) - k

        if remove <= 0:
            return 0

        return sum(counts[:remove])
