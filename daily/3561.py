class Solution:
    def resultingString(self, s: str) -> str:
        n = len(s)
        ans = [s[0]]
        i = 1

        def isCon(a, b):
            return (abs(ord(a) - ord(b))%24 == 1)

        while i<n:
            # compare top of ans and i-th the elem
            # if not consecutive (or if no top is there), add i-th elem do i+=1
            # else remove the top elem from array and do i+=1
            if len(ans)==0 or not isCon(ans[-1],s[i]):
                ans.append(s[i])
            else:
                ans.pop()
            i+=1
        return "".join(ans)