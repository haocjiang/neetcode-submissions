class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        # using Sorting, O(nlogn)
        return sorted(s) == sorted(t)