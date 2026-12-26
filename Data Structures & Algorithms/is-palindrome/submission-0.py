class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleanstr = [i for i in s if i.isalnum() == True]
        cleanstr = "".join(cleanstr).lower()
        if cleanstr == cleanstr[::-1]:
            return True
        return False