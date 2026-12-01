class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashSet = set()

        #iterate through the array
        for n in nums:
            if n in hashSet:
                return True
            hashSet.add(n)
        return False