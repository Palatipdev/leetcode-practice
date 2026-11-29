class Solution:
    def isPalindrome(self, s: str) -> bool:
        newString = ""
        i,j = 0, len(s) - 1

        while i < j:
            if not s[i].isalnum():
                i += 1
            elif not s[j].isalnum():
                j -= 1
            else:
                print(s[i],s[j])
                if s[i].lower() == s[j].lower():
                    i += 1
                    j -= 1
                    continue
                else:
                    return False
        print(s[i],s[j])
        return True