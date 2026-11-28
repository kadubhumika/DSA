class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # method + logic + apporch
        # hash_map
        hash_map = {}
        for i in range(len(nums)):
            hash_map[nums[i]] = hash_map.get(nums[i], 0) + 1
            # now choose top k count from hash_map
        sorted_keys = sorted(hash_map.keys(), key=lambda x: hash_map[x], reverse=True)
        output = sorted_keys[:k]
        return output

