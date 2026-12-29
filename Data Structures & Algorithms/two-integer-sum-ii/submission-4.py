class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # Pointers set at start and end of list
        left, right = 0, len(numbers) - 1

        # Loop until pointers meet
        while left < right:
            # Current Sum equals added values at pointers indexes
            currSum = numbers[left] + numbers[right]

            # Compare current sum to target since sorted move pointer based on value
            if currSum < target: # We know since sorted if we move lower pointer up we get higher value 
                left += 1
            elif currSum > target: # Higher pointer goes to left get lower value
                right -= 1
            else:
                return [left + 1, right + 1] # return indices which is 1-indexed
        return []
