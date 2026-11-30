class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        nums1 = nums[:-1]
        nums2 = nums[1:]

        def cal(num):
            one = num[-1]
            if len(num) == 1:
                return one
            two = max(num[-1], num[-2])

            # range
            for i in range(len(num)-3, -1, -1):
                temp = two
                two = max(num[i] + one, two)
                one = temp
            return two


        return max(cal(nums1), cal(nums2))
        