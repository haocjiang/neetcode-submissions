class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # #if string length different, return False
        # if len(s) != len(t):
        #     return False
        # #create two HashMap
        # countS, countT = {}, {}
        # #store each charater of the s/t as key, count of occurence as value
        # for i in range(len(s)):
        #     countS[s[i]] = 1 + countS.get(s[i],0)
        #     countT[t[i]] = 1 + countT.get(t[i],0)
        # #compare each key and value
        # return countS == countT

        #if allowed, we can use Counter() to check.
        return Counter(s) == Counter(t)