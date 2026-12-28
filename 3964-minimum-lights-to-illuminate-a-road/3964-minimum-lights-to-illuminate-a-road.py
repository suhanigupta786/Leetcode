class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i in range(n):
            v = lights[i]

            if v > 0:
                left = max(0, i - v)
                right = min(n, i + v + 1)

                diff[left] += 1
                diff[right] -= 1

        coverage = 0
        count = 0
        ans = 0

        for i in range(n):
            coverage += diff[i]

            if coverage == 0:
                count += 1
            else:
                ans += (count + 2) // 3
                count = 0

        ans += (count + 2) // 3

        return ans
