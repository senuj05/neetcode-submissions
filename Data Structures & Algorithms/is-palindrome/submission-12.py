class Solution:
    def isPalindrome(self, s: str) -> bool:
        # create an empty sting 
        newStr = ""

        # loop through each charachter in s
        for char in s:
            # if all the char in s are alnum()
            if char .isalnum():
                # we going convert into lower case
                newStr += char.lower();
        # return if the newStr is the same when its reversed
        return newStr == newStr[::-1];