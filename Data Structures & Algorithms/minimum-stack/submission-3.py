class MinStack:

    def __init__(self):
        self.stack = []
        self.topVal = -1
        self.minVals = []
        self.currMin = float('inf')

    def push(self, val: int) -> None:
        self.topVal += 1
        self.stack.append(val)
        if self.minVals and self.minVals[-1] < val:
            self.minVals.append(self.minVals[-1])
        else:
            self.minVals.append(val)





    def pop(self) -> None:
        if self.topVal != -1:
            self.stack.pop()
            self.minVals.pop()
            self.topVal -= 1


    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minVals[-1]
