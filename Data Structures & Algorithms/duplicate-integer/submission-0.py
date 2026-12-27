class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        my_dict = {}

        for item in nums:
            if item not in my_dict:
                my_dict[item] = 1
            else:
                my_dict[item] += 1
        
        for entry in my_dict.values():
            if entry > 1:
                return True
        
        return False