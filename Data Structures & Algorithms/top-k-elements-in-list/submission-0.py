class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hash_map = defaultdict(int)
        output = []

        for x in nums:
            hash_map[x] += 1

        sorted_keys = sorted(hash_map, key=lambda x: hash_map[x], reverse=True)

        for z in range(k):
            output.append(sorted_keys[z])

        return output