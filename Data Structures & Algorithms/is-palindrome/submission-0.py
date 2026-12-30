class Solution:
    def isPalindrome(self, s: str) -> bool:
        special = [i.lower() for i in s if i.isalnum()]
        for i in range(len(special)):
            if special[i] != special[-1 -i]:
                return False
        return True

        