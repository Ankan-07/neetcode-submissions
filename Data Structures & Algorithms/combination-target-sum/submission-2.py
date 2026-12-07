class Solution:
    
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        ans = []
        
        def cs(idx,path,sum):
            if sum==target:
                ans.append(path[:])
                return
            if sum>target or idx>=len(nums):
                return
            path.append(nums[idx])
            cs(idx,path,sum+nums[idx])
            path.pop()

            cs(idx+1,path,sum)
        cs(0,[],0)
        return ans