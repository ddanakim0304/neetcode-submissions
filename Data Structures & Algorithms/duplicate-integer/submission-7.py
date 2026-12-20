class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # edge case: []

        # 1. create seen dict and go through the list if value > 1 in any key then we terminate
        # 2. convert num list to set and compare it with the original list. turn it into length and compare

        seen = {}

        for num in nums:
            if num not in seen:
                seen[num] = 1
            else:
                return True
        return False

