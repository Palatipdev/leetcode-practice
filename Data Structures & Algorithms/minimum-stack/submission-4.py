class MinStack:

    def __init__(self):
        self.stack = []
        self.minVals = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if self.minVals and self.minVals[-1] < val:
            self.minVals.append(self.minVals[-1])
        else:
            self.minVals.append(val)





    def pop(self) -> None:
        if self.stack:
            self.stack.pop()
            self.minVals.pop()


    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minVals[-1]
