import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # count it on dict (maybe use Counter? but just do it by hand)
        # sort the dict (idk how to do it) and give output -- use max?

        # create a min heap and pop the parent node when it exceeds length k

        # create count dict
        count = {}

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        heap = []

        for num, cnt in count.items():
            heapq.heappush(heap, (cnt, num))
            if len(heap) > k:
                heapq.heappop(heap)
        return [item[1] for item in heap]


