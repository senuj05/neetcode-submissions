class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # we are going to sort it first
        if not nums:
            return False
        nums.sort()

        # check if rhe cureent and one before the samw char
        for i in range(1,len(nums)):
            if nums[i-1] == nums[i]:
                return True;
            
        return False