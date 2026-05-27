class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        result = []
        first, last = 0, len(numbers)-1

        while numbers[first] < numbers[last]: 
            thesum = numbers[first] + numbers[last]
            if thesum == target:  
                result.append(first+1)
                result.append(last+1)
                return result
            elif thesum > target: 
                last -= 1
            elif thesum < target: 
                first +=1
        
        return result

        