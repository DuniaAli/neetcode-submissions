"""
Problem: Find the two nunmbers in the array that can be summed together to equal the target

Time: O(n)
Space: O(n)

Solution:
two sums pattern 
"""


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}

        for i, num in enumerate(nums):
            need = target - num

            if need in seen:
                return[seen[need], i]
            seen[num] = i

      

  

        