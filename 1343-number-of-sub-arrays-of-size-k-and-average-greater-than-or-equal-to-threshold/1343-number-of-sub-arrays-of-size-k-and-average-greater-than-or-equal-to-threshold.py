class Solution:
    def numOfSubarrays(self, arr, k, threshold):
        target = k * threshold

        window_sum = sum(arr[:k])
        ans = 1 if window_sum >= target else 0

        for i in range(k, len(arr)):
            window_sum += arr[i]
            window_sum -= arr[i - k]

            if window_sum >= target:
                ans += 1

        return ans