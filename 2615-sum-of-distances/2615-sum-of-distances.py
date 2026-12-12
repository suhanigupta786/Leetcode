
class Solution:
    def distance(self, nums: list[int]) -> list[int]:
        d = {}

        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]] = []
            d[nums[i]].append(i)

        ans = [0] * len(nums)

        for indices in d.values():
            total = sum(indices)
            prefix = 0
            count = len(indices)

            for i in range(count):
                x = indices[i]

                left = x * i - prefix

                right = (total - prefix - x) - x * (count - i - 1)

                ans[x] = left + right

                prefix += x

        return ans
