class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        result = [1] * len(nums)
        right = 1
        left = 1

        for n in range(len(nums)):
            result[n] = left
            left *= nums[n]

        for n in range(len(nums) - 1, -1, -1):
            result[n] *= right
            right *= nums[n]

        return result
