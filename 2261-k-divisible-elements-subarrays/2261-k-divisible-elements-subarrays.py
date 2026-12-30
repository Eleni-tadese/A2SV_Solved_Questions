class Solution:
    def countDistinct(self, nums, k, p):
        n = len(nums)

        seen = set()

        for i in range(n):
            divisible = 0
            sub = []

            for j in range(i, n):

                sub.append(nums[j])

                if nums[j] % p == 0:
                    divisible += 1

                if divisible > k:
                    break

                seen.add(tuple(sub))

        return len(seen)