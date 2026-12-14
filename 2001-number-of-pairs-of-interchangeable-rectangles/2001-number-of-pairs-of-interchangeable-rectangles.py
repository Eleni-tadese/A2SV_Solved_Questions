from collections import defaultdict
from math import gcd
from typing import List

class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:
        ratio_counts = defaultdict(int)
        pairs = 0

        for w, h in rectangles:
            g = gcd(w, h)
            key = (w // g, h // g)
            pairs += ratio_counts[key]
            ratio_counts[key] += 1

        return pairs