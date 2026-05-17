from collections import defaultdict
from operator import itemgetter
type Store = Dict[int,int]
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = defaultdict(int)
        for num in nums:
            d[num] += 1

        items = sorted(d.items(),key=itemgetter(1), reverse=True)

        return [item[0] for item in items[:k]]
    