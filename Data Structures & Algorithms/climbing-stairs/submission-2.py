class Solution:
    def climbStairs(self, n: int) -> int:

        l=1
        re=1

        for r in range(2,n+1):

            val= l + re
            l=re
            re=val    

        return re
