class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #create a hashmap
        hashMap = {}

        #interate the nums and calculate the difference between each and the target
        #check if the difference already exist in the hashMap
        for i, n in enumerate(nums):
            diff = target - n
            if diff in hashMap:
                return [hashMap[diff], i]
            hashMap[n] = i
        return
            
