class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        bulbs = min(n, 6)
        states = set()

        for mask in range(16):
            count = 0

            for j in range(4):
                if mask & (1 << j):
                    count += 1

            if count > presses:
                continue

            if (presses - count) % 2 != 0:
                continue

            state = [1] * bulbs

            for j in range(4):
                if mask & (1 << j):
                    for i in range(bulbs):
                        if j == 0:
                            state[i] ^= 1
                        elif j == 1 and (i + 1) % 2 == 0:
                            state[i] ^= 1
                        elif j == 2 and (i + 1) % 2 == 1:
                            state[i] ^= 1
                        elif j == 3 and (i + 1) % 3 == 1:
                            state[i] ^= 1

            states.add(tuple(state))

        return len(states)
