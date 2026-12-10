class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        #linear time, using dict
        seen = {}
        for i, num in enumerate(nums):
            compliment = target - num
            if compliment in seen:
                return [seen[compliment], i]
            seen[num] = i
            