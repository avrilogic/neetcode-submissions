from collections import defaultdict
from typing import List

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        scored = defaultdict(int)
        for num in nums:
            scored[num] += 1
        
        res = list()
        for num, sc in scored.items():
            res.append((num, sc))
            
        res.sort(key=lambda item: item[1], reverse=True)
        
        return [item[0] for item in res[:k]]