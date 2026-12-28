class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        d = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                d[max(0, i - v)] += 1
                d[min(n - 1, i + v) + 1] -= 1
        c = 0
        for i in range(n):
            c += d[i]
            d[i] = c
        ans = i = 0
        while i < n:
            if d[i] == 0:
                ans += 1
                i += 3
            else:
                i += 1
        return ans