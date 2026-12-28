class Minstack:
    def __init__(self):
        self.stack = []

    def push(self, data: int) -> None:
        if len(self.stack) == 0:
            self.stack.append([data, data])
        else:
            if self.stack[-1][1] < data:
                self.stack.append([data, self.stack[-1][1]])
            else:
                self.stack.append([data, data])
        return self.stack

    def pop(self):
        if len(self.stack) == 0:
            return -1
        return self.stack.pop()[0]

    def top(self):
        return self.stack[-1][0]

    def getmin(self) -> int:
        return self.stack[-1][1]


obj = Minstack()

print(obj.push(85))
print(obj.push(-99))
print(obj.push(67))
print(obj.getmin())
