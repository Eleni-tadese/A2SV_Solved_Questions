from collections import defaultdict
from typing import List

class Solution:
    def numIdenticalPairs(self, nums: List[int]) -> int:
        counts = defaultdict(int)
        good_pairs = 0
        
        for num in nums:
            # Each previous occurrence of `num` pairs with this new one
            good_pairs += counts[num]
            counts[num] += 1
            
        return good_pairs