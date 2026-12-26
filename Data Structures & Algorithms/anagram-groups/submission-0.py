class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # def groupAnagrams(strs):
        groups = {}                # empty set of boxes

        for word in strs:
            key = "".join(sorted(word)) # make the label: "eat" -> "aet"

            if key not in groups:      # no box with this label yet?
                groups[key] = []             # create an empty box

            groups[key].append(word)         # put the word in its box

        return list(groups.values()) # hand back the contents of every box