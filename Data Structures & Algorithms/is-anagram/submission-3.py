class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        groupS, groupT = {} ,{}
        if len(s) != len(t):
            return False

        for i in range(len(s)):
            groupS[s[i]] = 1 + groupS.get(s[i],0)
            groupT[t[i]] = 1 + groupT.get(t[i],0)
        for m in groupS:
            if groupS[m] != groupT.get(m,0):
                return False
        return True