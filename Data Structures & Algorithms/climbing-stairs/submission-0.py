class Solution:
    def climbStairs(self, n: int) -> int:
        dp=[-1] * (n+1)

        dp[0]=1
        dp[1]=1

        for r in range(2,n+1):

            val= dp[r-1] + dp[r-2]

            dp[r] = val

        return dp[n]
