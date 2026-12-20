class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # edge case: []

        # 1. create seen dict and go through the list if value > 1 in any key then we terminate
        # 2. convert num list to set and compare it with the original list. turn it into length and compare
        # 3. use hash set (set) to write it.

        seen = set()

        for num in nums:
            if num not in seen:
                seen.add(num)
            else:
                return True
        return False

