class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        index=-2
        res=0
        ham=list(hamsters)
        if ham[0]=="H":
            if len(ham)>1 and ham[1]==".":
                ham[1]="F"
                res+=1
            else:
                return -1
        for i in range(1,len(ham)):
            if ham[i]=="H" and ham[i-1]!="F":
                res+=1
                if i+1!=len(ham) and ham[i+1]==".":
                    ham[i+1]="F"
                elif ham[i-1]==".":
                    ham[i-1]="F"
                else:
                    return -1
        return res

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna