class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest = max(abs(nums[0]), abs(nums[1]))
        largest2 = min(abs(nums[0]), abs(nums[1]))
        for i in range(2, len(nums)):
            if abs(nums[i])>largest:
                largest2 = largest
                largest = abs(nums[i])
            elif abs(nums[i])>largest2:
                largest2 = abs(nums[i])
        ans= largest2*largest
        if ans >=0 :
            return ans*10**5
        else:
            return ans*(-1)*(10**5)
        