class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        count = {}

        for c in strs:
            key = "".join(sorted(c))

            if key not in count:
                count[key] = []

            count[key].append(c)
        return list(count.values())