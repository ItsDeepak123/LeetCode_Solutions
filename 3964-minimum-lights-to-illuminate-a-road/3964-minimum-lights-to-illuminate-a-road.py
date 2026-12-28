class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark coverage from existing bulbs
        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)

                diff[l] += 1
                diff[r + 1] -= 1

        ans = 0
        active = 0
        added_right = -1

        for i in range(n):
            active += diff[i]

            # Already covered by an additional bulb
            if i <= added_right:
                continue

            # If not covered, place a new bulb
            if active == 0:
                ans += 1
                pos = min(i + 1, n - 1)
                added_right = min(n - 1, pos + 1)

        return ans