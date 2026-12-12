class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums=[abs(i) for i in nums]
        nums.sort()
        res=nums[-1]*nums[-2]*100000
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna