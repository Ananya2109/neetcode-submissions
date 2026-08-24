class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m = {}
        for i,n in enumerate(nums):
            if n not in m:
                m[n] = i
            diff = target - n
            if diff in m and m[diff]!=i:
                return [m[diff],i]



        # l = len(nums)
        # r = []
        # for i in range(l):
        #     for j in range(i+1,l):
        #         if nums[i] + nums[j] == target:
        #             r.append(i)
        #             r.append(j)
        #             return r