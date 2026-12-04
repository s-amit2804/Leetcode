class Solution:
    def numberOfRounds(self, loginTime: str, logoutTime: str) -> int:
        login=60*int(loginTime[0:2])+int(loginTime[3:])
        logout=60*int(logoutTime[0:2])+int(logoutTime[3:])
        if logout<login:
            logout+=24*60
        if login%15!=0:
            login=(1+(login)//15)*15
        if logout%15!=0:
            logout=((logout)//15)*15
        print(login,logout)
        return max(0,(logout-login)//15)

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna