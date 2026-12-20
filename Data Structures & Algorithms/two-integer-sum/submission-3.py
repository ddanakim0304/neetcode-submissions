class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # 1. go through all of the list one by one (N^2)
        # 2. create need hash map and check it


        # create seen dictionary and key: num, value: index
        # check if current number's target - num is in seen.
        # then find seen's (target-num)'s index from seen map, and current num's index

        seen = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff not in seen:
                seen[n] = i
            else:
                return [seen[diff], i]
