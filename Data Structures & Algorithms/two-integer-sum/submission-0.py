class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        numsdict = {value: index for index, value in enumerate(nums)}

        for index, value in enumerate(nums):
            missing = target - value
            if missing in numsdict and numsdict[missing] != index:
                return [index,numsdict[missing]]

        return []