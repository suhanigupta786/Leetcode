class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = [-1] * 26
        ans = 0

        for i in range(n):
            index = ord(s[i]) - ord('a')

            ans += (i - last[index]) * (n - i)

            last[index] = i

        return ans
