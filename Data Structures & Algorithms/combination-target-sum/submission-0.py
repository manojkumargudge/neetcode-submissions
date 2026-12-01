class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result =[]
        path = []

        def dfs(start,total):
            if total == target:
                result.append(path.copy())
                return

            if total>target or start==len(nums):
                return
            
            path.append(nums[start])

            dfs(start,total+nums[start])
            path.pop()

            dfs(start+1,total)

        dfs(0,0)
        return result


            
            
        