class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #assign a dictionary with default list
        result = defaultdict(list)
        #iterage each string in the strs and assign a list for each of 26 characters so we can count the occurence
        for s in strs:
            count = [0] * 26 #an array of size 26

            #iterage each character in the string, if the charater occurs once, plus 1
            for c in s:
                count[ord(c) - ord("a")] += 1
            
            result[tuple(count)].append(s)

        return list(result.values())