class Solution:
    def isPalindrome(self, s: str) -> bool:
        newString = ""
        for char in s:
            charASC = ord(char)
            if (charASC >= ord("0") and charASC <= ord("9")) or (charASC >= ord("a") and charASC <= ord("z")) or (charASC >= ord("A") and charASC <= ord("Z")):
                newString += char
        
        reverseString = newString[::-1]
        print(newString)
        print(reverseString)
        return newString.lower() == reverseString.lower()