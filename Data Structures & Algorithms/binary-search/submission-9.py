class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l,r=0,len(nums)-1
        i=(l+r)//2

        while nums[i]!=target and l<r:
            if target>nums[i]:
                l=i+1
                i=(r+l)//2
            elif target<nums[i]:
                r=i-1
                i=(r+l)//2
        if nums[i]==target:
            return i
        return -1