class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        mySet = {}
        for i, n in enumerate(numbers):
            complement = target - n
            if complement in mySet:
                return [mySet[complement] + 1, i + 1]
            mySet[n] = i
