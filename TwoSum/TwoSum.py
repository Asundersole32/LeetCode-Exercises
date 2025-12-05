class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        valid_index = []
        
        for i in range(len(nums)):
            check_number = nums[i]
            
            if check_number > target:
                pass
            
            next_index = i+1

            while(next_index <= len(nums)-1):
                sum_numbers = check_number + nums[next_index]

                if sum_numbers == target:
                    valid_index.append(i)
                    valid_index.append(next_index)
                    return valid_index
                else:
                    next_index += 1
            
solution = Solution()

#Teste 1

nums_1 = [2,7,11,15]
targe_1 = 9

test_1 = solution.twoSum(nums_1, targe_1)
print(test_1)

#Teste 2

nums_2 = [3,2,4]
targe_2 = 6

test_2 = solution.twoSum(nums_2, targe_2)
print(test_2)

#Teste 3

nums_3 = [3,3]
targe_3 = 6

test_3 = solution.twoSum(nums_3, targe_3)
print(test_3) 

#Teste 4

nums_4 = [0,4,3,0]
targe_4 = 0

test_4 = solution.twoSum(nums_4, targe_4)
print(test_4) 