class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        ans = []
        nums.sort()
        nums.sort()
        for i in range(len(nums)-1):
            l , r  = i + 1 , len(nums) - 1
            while l < r:
                if nums[l] + nums[r] < -(nums[i]):
                    l += 1
                elif nums[l] + nums[r] > -(nums[i]):
                    r -= 1
                else:
                    temp = [nums[i],nums[l],nums[r]]
                    temp.sort()
                    if temp in ans:
                        pass
                    else:
                        ans = ans + [temp]
                    l += 1
        return ans          