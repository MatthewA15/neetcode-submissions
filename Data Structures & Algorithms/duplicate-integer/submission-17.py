class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        
        #sort through list

        #find if the number has been seen before

        #if it has then return True

        #if not return False

        # in order to have the number stored we will use a set


        seen = set()

        for n in nums:
            if n in seen:
                return True
            seen.add(n)
        return False