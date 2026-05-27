class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = {}
        for num in nums: 
            if num not in frequency.keys(): 
                frequency[num] = 1
            else: 
                frequency[num] += 1 

        #sort the frequency 
        sorted_frequency = sorted(
            frequency.items(), 
            key = lambda x: x[1], 
            reverse = True
        )

        result = []
        for i in range(k): 
            result.append(sorted_frequency[i][0])
        
        return result

        