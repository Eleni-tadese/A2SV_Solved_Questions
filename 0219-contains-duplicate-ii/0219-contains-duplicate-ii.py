class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        if k <= 0:
            return False

        window: set[int] = set()

        for i, num in enumerate(nums):
            if num in window:
                return True

            window.add(num)

            if len(window) > k:
                window.remove(nums[i - k])

        return False