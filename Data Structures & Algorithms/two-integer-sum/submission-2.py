class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create a hashmap to store the value and index
        hashMap = {}

        #iterate through the array nums and calculate the difference
        #if difference is not in the hashMap yet, add it then go to the next one.
        for i, n in enumerate(nums):
            diff = target - n
            if diff in hashMap:
                return [hashMap[diff], i]
            hashMap[n] = i
        return

