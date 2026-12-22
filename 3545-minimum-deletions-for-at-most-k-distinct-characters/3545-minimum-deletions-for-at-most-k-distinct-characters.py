from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = list(Counter(s).values())

        freq.sort()

        deletions = 0

        
        while len(freq) > k:
            deletions += freq.pop(0)

        return deletions