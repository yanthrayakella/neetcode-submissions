class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = [1]
        left = 1 
        for i in range(len(nums)-1):
            left *= nums[i] 
            output.append(left)

        right = 1 
        for i in range(len(nums)-1,-1,-1):
            output[i] *= right
            right *= nums[i]
        return output
            

        
             


        