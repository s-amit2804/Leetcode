class Solution:
    def weightedSum(self, parents: list[int], nums: list[int]) -> int:
        
        g=[[] for i in range(len(nums))]
        for i in range(0,len(parents)):
            if parents[i]>=0:
                g[parents[i]].append(i)
        res=0
        def height(i):
            x=0
            for p in g[i]:
                x=max(x,height(p)+1)
            return x
        h=height(0)+1
        def helper(i,d):
            ans= nums[i]*(h-d+1)
            for x in g[i]:
                ans+=helper(x,d+1)
            return ans
        return helper(0,1)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna