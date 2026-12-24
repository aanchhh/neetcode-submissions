class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {} #map ka python version -> dict
        
        for i, num in enumerate(nums): #means i=index, num=value of all numbers in nums -> being called by enumerate function
            need = target - num #finds which number should the logic search for in seen to meet the goal
            if need in seen:
                return[seen[need], i] #returns the value, index
            seen[num] = i #store after checking so you dont pair number with itself