class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        d = {}

        for i in range(len(nums)):
            d[nums[i]] = i

        for x, y in operations:
            index = d[x]
            nums[index] = y
            d[y] = index

        return nums
