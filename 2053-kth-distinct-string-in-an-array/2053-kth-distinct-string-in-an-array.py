
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq = {}

        for s in arr:
            if s not in freq:
                freq[s] = 0
            freq[s] += 1

        for s in arr:
            if freq[s] == 1:
                k -= 1

                if k == 0:
                    return s

        return ""
