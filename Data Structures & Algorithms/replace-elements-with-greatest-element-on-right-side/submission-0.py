class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        positiondict = {}
        for i,n in enumerate(arr):
            positiondict[n] = i
        l = len(arr)
        res = [-1] * l
        for i in range(l-1):
            max_in_range = max(arr[i+1:l])
            res[i] = max_in_range

        return res