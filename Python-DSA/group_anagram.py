from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # method + apporch
        anagram_map = defaultdict(list)
        for word in strs:
            key = "".join(sorted(word))
            anagram_map[key].append(word)
        dict_val = dict(anagram_map)
        return list(dict_val.values())
