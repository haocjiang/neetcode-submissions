class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #create a hashMap to store the index and its value
        hashmap = {}

        #iterate the array and get the difference of the number and target, to find if the value exists in the array
        for i, n in enumerate(nums):
            diff = target - n
            if diff in hashmap:
                return [hashmap[diff], i]
            hashmap[n] = i
        
        return
