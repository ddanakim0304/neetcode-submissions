class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # brute force
        # two pointer

        # first value is the output --> use two pointers to get the sum
        # O(N^2)??

        nums.sort()
        
        output = []

        for i, num in enumerate(nums):
            if i > 0 and nums[i] == nums[i-1]:
                continue

            r = len(nums) - 1
            l = i + 1
            while l < r:
                if nums[l] + nums[r] > -num:
                    r -= 1
                elif nums[l] + nums[r] < -num:
                    l += 1
                else:
                    output.append([num, nums[r], nums[l]])
                    r -= 1
                    l += 1

        final_output = []

        for o in output:
            if o not in final_output:
                final_output.append(o)
        return final_output

            

            