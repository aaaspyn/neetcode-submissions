class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        box = []
        for s in stones: 
                box.append(-s)
            
        heapq.heapify(box)
            
        while len(box) > 1: 
            x = -heapq.heappop(box)
            y = -heapq.heappop(box)
            if y != x: 
                heapq.heappush(box, -(x - y))
        return -box[0] if box else 0 