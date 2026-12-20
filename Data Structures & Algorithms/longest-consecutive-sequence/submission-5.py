class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # can't sort
        
        # create a set, counter
        # check wehther nums[i] - 1 exists. 
        # if it doesn't exist, check whether nums[i] + 1 exist.. on and on and increment counter (there should be a max counter to compare different sequences)
        # skip the ones that has nums[i] - 1


        nums_set = set(nums)
        max_cnt = 0
        cnt = 0

        for num in nums_set:
            if (num - 1) not in nums_set:
                while (num + cnt) in nums_set:
                    print(num+cnt, num)
                    cnt += 1
            if max_cnt < cnt:
                max_cnt = cnt
            cnt = 0
        return max_cnt