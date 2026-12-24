class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # have a set
        # go through set and save number into dictionary while also comparing the number with target (if its target-diff then we have our answer)
        #if we find it, return the indicies i,j
        #if not, keep looping through until we find the answer
        #the set should save the numbers to a stored value/key so its easy to compare (hence hashmap)

        hashmap = {}

        for i, n in enumerate(nums):
            diff = target - n
            if diff in hashmap:
                return [hashmap[diff], i]
            hashmap[n] = i
        return []