class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # two pointers
        # r = rightmost
        # l = leftmost
        # compute r+l --> if greater than target, decrease r, if smaller, increase l

        l = 0
        r = len(numbers) - 1

        while True:
            if numbers[l] + numbers[r] < target:
                l += 1
            elif numbers[l] + numbers[r] > target:
                r -= 1
            else:
                return [l+1, r+1]
