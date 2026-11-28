class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        store = {}

        for num in nums:
            store[num] = store.get(num, 0) + 1
        result = sorted(store, key=store.get, reverse=True) 
        return result[:k]     