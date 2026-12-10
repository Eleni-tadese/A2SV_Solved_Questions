class Solution:
    def isPalindrome(self, s: str) -> bool:
        n=[]
        for ch in s:
            if ch.isalnum():     
                n.append(ch.lower())
        print(n)
        
        l=0
        r=len(n)-1

        while l<r:
            if n[l] == n[r]:
                l+=1
                r-=1
            else:
                return False
        return True