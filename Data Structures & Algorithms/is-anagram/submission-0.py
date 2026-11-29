class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        #first make sure the len are same
        if len(s) != len(t):
            return False
        
        #create two HashMap
        countS, countT = {}, {}
        #use one of the string length to iterate
        for i in range(len(s)):
            countS[s[i]] = countS.get(s[i], 0) + 1
            countT[t[i]] = countT.get(t[i], 0) + 1
        #iterate by one Hashmap, if the count of charaters is different, return false
        for j in countS:
            if countS[j] != countT.get(j, 0):
                return False
        
        return True