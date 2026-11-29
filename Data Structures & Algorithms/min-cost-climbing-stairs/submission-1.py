class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        dp= [-1] * (len(cost) + 1)

        dp[0]= 0
        dp[1]=0

        for r in range(2,len(cost)+1):

            h1 = dp[r-1] + cost[r-1]

            h2 = cost[r-2] + dp[r-2]

            dp[r] = min(h1,h2)

        return dp[len(cost)]

