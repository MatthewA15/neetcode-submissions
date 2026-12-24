class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        #dictionary
        #check the length of each string in list
        #the strings that match in the dictionary must be in their own list
        #then outputted as such

        groups = {}
        for word in strs:
            key = "".join(sorted(word))
            if key in groups:
                groups[key].append(word)
            else:
                groups[key] = [word]
        return list(groups.values())

