class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashset = set()
        #loop through each number in the array
        for n in nums:
            #if n is in the hashset, meaning it's duplicate
            if n in hashset:
            #return true
                return True
            #otherwise, add n to the hashet
            hashset.add(n)
        return False