class Solution:
    def sub(self, idx:int, nums:List[int], path:List[int],ans:List[int]):
        
        if idx== len(nums):
            ans.append(path[:])
            return 
        #take:
        path.append(nums[idx])
        self.sub(idx+1, nums, path, ans)
        path.pop()

        #not take:
        self.sub(idx+1,nums,path,ans)

        

    def subsets(self, nums: List[int]) -> List[List[int]]:
        idx = 0
        path = []
        ans = []
        nums = nums
        self.sub(idx, nums,path,ans)
        return ans
