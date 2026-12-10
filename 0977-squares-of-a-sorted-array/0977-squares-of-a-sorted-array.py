class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        x=[]
        for n in nums:
            x.append(n**2)
        x.sort()
        return(x)