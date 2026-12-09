class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for indx, numb in enumerate(nums):
            need = target - numb
            if need in seen:
                return [seen[need], indx]
            else:
                seen[numb] = indx
        return []