class Solution:
    def minLights(self, lights):
        n = len(lights)
        diff = [0] * (n + 1)

        # Mark illumination ranges
        for i, radius in enumerate(lights):
            if radius > 0:
                left = max(0, i - radius)
                right = min(n - 1, i + radius)

                diff[left] += 1
                if right + 1 < n:
                    diff[right + 1] -= 1

        ans = 0
        cover = 0
        dark = 0

        # Count dark segments
        for i in range(n):
            cover += diff[i]

            if cover == 0:
                dark += 1
            else:
                ans += (dark + 2) // 3
                dark = 0

        ans += (dark + 2) // 3

        return ans