class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))

        def find(x):
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        ans = []

        for u, v in requests:
            pu = find(u)
            pv = find(v)

            valid = True

            if pu != pv:
                for x, y in restrictions:
                    px = find(x)
                    py = find(y)

                    if (pu == px and pv == py) or (pu == py and pv == px):
                        valid = False
                        break

            ans.append(valid)

            if valid:
                parent[pu] = pv

        return ans
