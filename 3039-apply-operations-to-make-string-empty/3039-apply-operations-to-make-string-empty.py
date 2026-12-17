class Solution:
    def lastNonEmptyString(self, s: str) -> str:
        d=dict()
        for i in s:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        mx=max(d.values())
        res=[]
        v=set()
        for i in range(len(s)-1,-1,-1):
            if d[s[i]]==mx and s[i] not in v:
                v.add(s[i])
                res.append(s[i])
        return "".join(res)[::-1]

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna