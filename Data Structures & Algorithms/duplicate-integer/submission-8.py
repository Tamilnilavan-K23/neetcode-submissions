class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hm={}
        for num in nums:
            hm[num]=hm.get(num,0)+1
        
        for key ,val in hm.items():
            if hm[key] >= 2:
                return True
        return False