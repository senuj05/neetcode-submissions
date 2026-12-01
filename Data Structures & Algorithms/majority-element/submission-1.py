class Solution:
    def majorityElement(self, nums):
        n = len(nums)
        #  when we sort, the majority element must stay in the middle position
        nums.sort()
        return nums[n//2]