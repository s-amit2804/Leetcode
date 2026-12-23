class Solution:
    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:
        arr=[]
        for i in range(0,len(strs)):
            c=[0,0]
            for j in strs[i]:
                c[int(j)]+=1
            arr.append(c)
        @cache
        def helper(index,c0,c1):
            if index==len(strs):
                return 0
            if c0<arr[index][0] or c1<arr[index][1]:
                return helper(index+1,c0,c1)
            return max(helper(index+1,c0,c1),1+helper(index+1,c0-arr[index][0],c1-arr[index][1]))
        return helper(0,m,n)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna