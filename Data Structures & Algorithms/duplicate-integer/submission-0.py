class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        l = len(nums)-1
        nums.sort()
        for i in range(l):
            if nums[i] == nums[i+1]:
                return True
        return False