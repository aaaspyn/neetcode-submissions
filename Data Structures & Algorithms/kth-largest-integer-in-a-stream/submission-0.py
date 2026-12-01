class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.box = []

        for num in nums:
            self.add(num)

    def add(self, val: int) -> int:
        heapq.heappush(self.box, val)
        if len(self.box) > self.k:
            heapq.heappop(self.box)
        return self.box[0]