class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        
        # stored the dictionary for that 
        myDict = {}
        
        for number in nums: 
            if number not in myDict.keys(): 
                myDict[number] = 1
            else: 
                return number
                
        