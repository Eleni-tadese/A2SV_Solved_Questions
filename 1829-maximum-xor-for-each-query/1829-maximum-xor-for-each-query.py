class Solution:
    def getMaximumXor(self, nums, maximumBit):
        xs = 0

        for x in nums:
            xs ^= x

        mask = (1 << maximumBit) - 1
        ans = []

        for i in range(len(nums) - 1, -1, -1):
            ans.append(xs ^ mask)
            xs ^= nums[i]

        return ans