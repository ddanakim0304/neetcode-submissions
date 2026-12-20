import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count the number with hash map
        # create min heap then pop if heap length > k
        count = {}
        for num in nums:
            count[num] = 1 + count.get(num, 0)

        heap = []
        
        for num, freq in count.items():
            if len(heap) < k:
                heapq.heappush(heap, (freq, num))
            else:
                heapq.heappush(heap, (freq, num))
                heapq.heappop(heap)
        return [num for freq, num in heap]






