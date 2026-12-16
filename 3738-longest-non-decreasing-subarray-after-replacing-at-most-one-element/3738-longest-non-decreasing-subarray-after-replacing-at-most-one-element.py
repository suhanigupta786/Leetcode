class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)

        if n == 1:
            return 1

        pref = [1] * n
        suff = [1] * n

        for i in range(1, n):
            if nums[i] >= nums[i - 1]:
                pref[i] = pref[i - 1] + 1

        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                suff[i] = suff[i + 1] + 1

        ans = max(pref)

        ans = max(ans, suff[1] + 1)
        ans = max(ans, pref[n - 2] + 1)

        for i in range(1, n - 1):
            ans = max(ans, pref[i - 1] + 1)
            ans = max(ans, suff[i + 1] + 1)

            if nums[i - 1] <= nums[i + 1]:
                ans = max(ans, pref[i - 1] + 1 + suff[i + 1])

        return min(ans, n)
