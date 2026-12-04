class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        #create HashMap for both strings. So the TC will be O(n)
        #use hashMap to count the occurence of each element in the string.
        countS, countT = {}, {}

        for i in range(len(s)):
            countS[s[i]] = 1 + countS.get(s[i], 0)
            countT[t[i]] = 1 + countT.get(t[i], 0)
        
        #compare both hashMap
        return countS == countT