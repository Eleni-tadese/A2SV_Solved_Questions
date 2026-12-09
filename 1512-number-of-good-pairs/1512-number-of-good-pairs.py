from collections import defaultdict
class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        counts: dict[int, int] = defaultdict(int)
        good_pairs = 0

        for num in nums:
            good_pairs += counts[num]
            counts[num] += 1

        return good_pairs