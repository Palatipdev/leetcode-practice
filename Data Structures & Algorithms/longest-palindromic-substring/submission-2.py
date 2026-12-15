class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        #   i can think of a brute force approach where we return the highest length recursion expanding out at every character

        def domain_expansion(left,right):
            
            pal = ""
            while left >= 0 and right <= len(s) - 1:


                if s[left] == s[right]:
                    pal = s[left:right+1]
                    left -= 1
                    right += 1

                else:
                    break

            return (len(pal),pal)

        best = (0,"")
        for i in range(0,len(s)):
            best = max(best,domain_expansion(i,i) , key = lambda item:item[0])
            best = max(best,domain_expansion(i,i+1) , key = lambda item:item[0])
            
        return best[1]
