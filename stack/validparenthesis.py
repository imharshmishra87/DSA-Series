class Solution:
    def __init__(self):
        self.stack = []

    def validParenthesis(self, s: str) -> bool:
        for i in s:
            if i == "(" or i == "{" or i == "[":
                self.stack.append(i)
            ch = self.stack.pop()
            if (
                ch == "["
                and i == "]"
                or ch == "("
                and i == ")"
                or ch == "{"
                and i == "}"
            ):
                continue
            return False

        return len(self.stack) == 0


obj = Solution()
print(obj.validParenthesis(s="()[]{}"))
