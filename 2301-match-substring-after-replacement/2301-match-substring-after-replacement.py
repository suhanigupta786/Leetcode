
class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        d = {}

        for old, new in mappings:
            if old not in d:
                d[old] = set()
            d[old].add(new)

        n = len(s)
        m = len(sub)

        for i in range(n - m + 1):
            match = True

            for j in range(m):
                if s[i + j] != sub[j]:
                    if sub[j] not in d or s[i + j] not in d[sub[j]]:
                        match = False
                        break

            if match:
                return True

        return False
