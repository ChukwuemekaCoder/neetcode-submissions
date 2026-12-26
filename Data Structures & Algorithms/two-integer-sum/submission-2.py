class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        res = []
        hashset = {}

        for i in range(len(nums)):
            diff = target - nums[i]
            if diff in hashset:
                res.append(hashset[diff])
                res.append(i)
            else:
                hashset[nums[i]] = i
        
        return res