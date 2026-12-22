from typing import List

class Solution:
    def garbageCollection(self, garbage: List[str], travel: List[int]) -> int:
        n = len(garbage)

        # Prefix sums of travel times
        prefix = [0] * n
        for i in range(1, n):
            prefix[i] = prefix[i - 1] + travel[i - 1]

        total = 0
        last = {'M': 0, 'P': 0, 'G': 0}

        for i in range(n):
            total += len(garbage[i])
            for ch in garbage[i]:
                last[ch] = i

        for ch in "MPG":
            total += prefix[last[ch]]

        return total