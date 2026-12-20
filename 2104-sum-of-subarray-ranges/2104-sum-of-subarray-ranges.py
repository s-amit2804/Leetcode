class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        res=0
        n=len(nums)
        for i in range(0,n):
            mx=-1000000001
            mn=1000000001
            for j in range(i,n):
                mx=max(mx,nums[j])
                mn=min(mn,nums[j])
                res+=mx-mn
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna