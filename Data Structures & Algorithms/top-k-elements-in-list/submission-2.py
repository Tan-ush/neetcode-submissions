class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        from collections import defaultdict
        d = defaultdict(int)
        for n in nums:
            d[n] += 1
        sort = n

        dict = defaultdict(list)
        for a, b in d.items():
            dict[b].append(a)
        
        final = []
        n = len(nums)
        while k:
            if dict[n]:
                final.append(dict[n].pop())
                k -= 1
                continue
            n -= 1
        return final