class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        x = []
        l = 0
        r = len(nums) - 1

        while l <= r:
            left_sq = nums[l] ** 2
            right_sq = nums[r] ** 2

            if left_sq > right_sq:
                x.append(left_sq)
                l += 1
            else:
                x.append(right_sq)
                r -= 1

        x.reverse()
        return x