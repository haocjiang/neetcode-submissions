class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #create a hashmap
        hashMap = {}
        #loop through each element in nums
        for i, n in enumerate(nums):
            diff = target - n
            if diff in hashMap:
                return [hashMap[diff], i]
            hashMap[n] = i

        return
