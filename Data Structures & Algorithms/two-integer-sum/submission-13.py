class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for indx,number in enumerate(nums):
            need = target - number
            if need in seen:
                return [ seen[need], indx]
            else:
                seen[number] = indx
        return -1