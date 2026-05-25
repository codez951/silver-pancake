class Solution:
    def twoSum(self, nums, target: int):
        for numeral in nums:
            roomba = list(nums)
            roomba.remove(numeral)
            for i in roomba:
                if numeral + i == target:
                    one_num: int = nums.index(numeral)
                    if numeral == i:
                        second_num: int = nums.index(i, one_num + 1)
                    else:
                        second_num: int = nums.index(i)
                    return [one_num, second_num]

obj_1  = Solution()
print(obj_1.twoSum([7, 2, 1, 1], 9))