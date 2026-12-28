class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hash_map = defaultdict(list)
        for s in strs:
            ct = [0] * 26
            for a in s:
                ct[ord(a) - ord('a')] += 1
            hash_map[tuple(ct)].append(s)
        return list(hash_map.values())