
class Solution:
    def isPalindrome(self, a: int) -> bool:
        if a < 0:
            return False

        original = a
        reverse = 0

        while a > 0:
            digit = a % 10
            reverse = reverse * 10 + digit
            a //= 10

        return original == reverse
