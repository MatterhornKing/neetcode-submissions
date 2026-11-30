class Solution:
    def rob(self, nums: List[int]) -> int:
        one = nums[-1]
        if len(nums) == 1:
            return one
        two = max(nums[-1], nums[-2])

        for i in range(len(nums)-3, -1, -1):
            temp = two
            two = max(nums[i] + one, two)
            one = temp

        return two