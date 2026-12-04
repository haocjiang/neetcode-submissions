class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        #create a hashSet
        hashSet = set()

        #Check whether the number exists in the set. because set does not allow duplication.
        for n in nums:
            if n in hashSet:
                return True
            hashSet.add(n)
        return False