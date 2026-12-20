class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # 1. identify the alphabet combo in each string
            # sort

        # 2. group the same things into list
            # using hash map

        # sort all the str in strs
        sorted_strs = []
        for string in strs:
            sorted_strs.append("".join(sorted(string)))

        # create dict with key: storted str, value: [index]
        strs_dict = {}
        for i, sorted_str in enumerate(sorted_strs):
            if sorted_str in strs_dict:
                strs_dict[sorted_str].append(i)
            else:
                # initialize (is this necessary?)
                strs_dict[sorted_str] = [i]

        # output list based on the dict
        output = []

        for _, v in strs_dict.items():
            # local variable to store anagram index
            anagram_idx = []
            for index in v:
                anagram_idx.append(strs[index])
            output.append(anagram_idx)
        
        return output

        
        