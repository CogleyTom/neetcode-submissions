class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleanS = ''.join(char.lower() for char in s if char.isalnum())
        return cleanS == cleanS[::-1]