class Solution:
    def countCompleteSubarrays(self, nums):
        n = len(nums)

        total = len(set(nums))

        freq = {}
        ans = 0
        left = 0

        for right in range(n):
            freq[nums[right]] = freq.get(nums[right], 0) + 1

            while len(freq) == total:
                ans += n - right

                freq[nums[left]] -= 1

                if freq[nums[left]] == 0:
                    del freq[nums[left]]

                left += 1

        return ans