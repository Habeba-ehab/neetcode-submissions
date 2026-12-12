class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        n = len(arr)
        nums=[0]*n
        rightmax=-1
        for i in range(n-1,-1,-1):
            nums[i]=rightmax
            rightmax=max(arr[i],rightmax)
        return nums