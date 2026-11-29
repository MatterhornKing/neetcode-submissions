class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        pairs = {
            ")": "(",
            "]": "[",
            "}": "{"
        }
        for i, char in enumerate(s):
            if char not in pairs:
                stack.append(char)
                
            else:
                if stack and pairs[char] == stack[-1]:
                    stack.pop()
                else:
                    return False
                
        if stack:
            return False
        return True