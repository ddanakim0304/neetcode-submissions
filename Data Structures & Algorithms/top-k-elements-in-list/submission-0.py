class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count it on dict (maybe use Counter? but just do it by hand)
        # sort the dict (idk how to do it) and give output -- use max?
        
        freq = {}

        # populate the dict
        for num in nums:
            if num not in freq:
                freq[num] = 1
            else:
                freq[num] += 1
        
        # use key to sort the dictionary

        sorted_freq = sorted(freq.items(), key = lambda items: items[1], reverse = True)
        print(sorted_freq[:k])
        
        return [item[0] for item in sorted_freq[:k]]
        
