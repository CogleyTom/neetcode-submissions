class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleanS = ''.join(char for char in s if char.isalnum()).lower()
        left, right = 0, len(cleanS) - 1
        while left < right:
            if cleanS[left] == cleanS[right]:
                left += 1
                right -= 1
            else:
                return False
        return True