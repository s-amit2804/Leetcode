class Solution:
    def bulbSwitch(self, n: int) -> int:
        res=1
        while res*res<=n:
            res+=1
        return res-1

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna