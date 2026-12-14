class Solution:
    def countPairs(self, nums: list[int], d: int) -> int:
        def dsum(i):
            r=0
            while i>0:
                r+=i%10
                i=i//10
            return r
        s=dict()
        i=0
        res=0
        j=i+d
        while j<len(nums):
            x=dsum(nums[i])
            if x in s:
                s[x]+=1
            else:
                s[x]=1
            y=dsum(nums[j])
            if y in s:
                res+=s[y]
            i+=1
            j+=1
            # print(s,res)
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna