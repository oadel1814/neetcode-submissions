class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        mp = defaultdict(list)
        def calc_hash(s: str) -> int:
            freq = [0] * 26
            for c in s:
                freq[ord(c) - ord('a')] += 1
            return tuple(freq)

        for s in strs:
            mp[calc_hash(s)].append(s)
        
        return list(mp.values())
