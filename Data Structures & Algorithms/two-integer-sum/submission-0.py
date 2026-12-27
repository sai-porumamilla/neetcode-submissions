class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        prevMap = {} 
        for i, n in enumerate(nums):
            
            x = target - n

            if x in prevMap:
                return [prevMap[x], i]
            prevMap[n] = i
        return