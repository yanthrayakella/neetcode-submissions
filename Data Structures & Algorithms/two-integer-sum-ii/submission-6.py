class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0 
        right = len(numbers) - 1 

        while left <= right :
            if numbers[right] + numbers[left] == target:
                left , right = left+1 , right +1
                break
            elif numbers[right] + numbers[left] < target:
                left+= 1
            else:
                right -= 1
        return [left,right]
            
        