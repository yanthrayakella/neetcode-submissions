class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        dic  = {}
        for i in range(len(nums)):
            sum1 = 1
            if nums[i] in dic :
                output.append(dic[nums[i]])
                continue
            else:
                for j in range(len(nums)) :
                    if i == j :
                        pass
                    else:
                        sum1*= nums[j]
                dic[nums[i]] = sum1
                output.append(sum1)
        return output
        
             


        