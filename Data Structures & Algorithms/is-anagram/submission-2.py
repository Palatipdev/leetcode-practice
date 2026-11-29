class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        dictS = self.addDict(s)
        dictT = self.addDict(t)

        for key in dictS:
            try:
                if dictS[key] != dictT[key]:
                    return False
            except KeyError:
                return False
                
        for key in dictT:
            try:
                if dictS[key] != dictT[key]:
                    return False
            except KeyError:
                return False
        return True

    def addDict(self, v):
        myDict = {}
        for char in v:
            if char in myDict:
                myDict[char] += 1
            else:
                myDict[char] = 1
        return myDict