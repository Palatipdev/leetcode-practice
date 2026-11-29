class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        dictS = self.addDict(s)
        dictT = self.addDict(t)

            
        for key in dictS:
            val = dictT.get(key,0)
            if val != dictS[key]:
                return False
        return True



    def addDict(self, v):
        myDict = {}
        for char in v:
            myDict[char] = myDict.get(char,0) + 1
        return myDict