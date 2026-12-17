class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        preLen = [1] * n
        preDiff = [0] * n

        ans = 1

        for i in range(1, n):
            d = nums[i] - nums[i - 1]

            if i > 1 and d == preDiff[i - 1]:
                preLen[i] = preLen[i - 1] + 1
            else:
                preLen[i] = 2

            preDiff[i] = d
            ans = max(ans, preLen[i])

        if ans == n:
            return n

        ans += 1

        sufLen = [1] * n
        sufDiff = [0] * n

        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]

            if i < n - 2 and d == sufDiff[i + 1]:
                sufLen[i] = sufLen[i + 1] + 1
            else:
                sufLen[i] = 2

            sufDiff[i] = d

        for i in range(1, n - 1):
            d = nums[i + 1] - nums[i - 1]

            if d % 2 != 0:
                continue

            diff = d // 2

            if preDiff[i - 1] == diff:
                ans = max(ans, preLen[i - 1] + 2)

            if sufDiff[i + 1] == diff:
                ans = max(ans, sufLen[i + 1] + 2)

            if preDiff[i - 1] == diff and sufDiff[i + 1] == diff:
                ans = max(ans, preLen[i - 1] + sufLen[i + 1] + 1)

        return ans
