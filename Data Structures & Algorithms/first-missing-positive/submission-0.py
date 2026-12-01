class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        # we sort the array first
        nums.sort()
        #  initialize the missing value to 1
        missed_val = 1

        for  num in nums:
            #  if num ia equal to missing value, we increament by 1
            if num > 0 and missed_val == num:
                missed_val += 1
        
        return missed_val
