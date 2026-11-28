class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        mySet = {}
        for i, num in enumerate(numbers):
            complement = target - num
            if complement in mySet:
                return [mySet[complement] + 1, i + 1]
            mySet[num] = i