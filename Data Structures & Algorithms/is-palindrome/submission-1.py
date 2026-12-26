class Solution:
    def isPalindrome(self, s: str) -> bool:
        cleanstr = [i.lower() for i in s if i.isalnum() == True]
        cleanstr = "".join(cleanstr)
        return cleanstr == cleanstr[::-1]