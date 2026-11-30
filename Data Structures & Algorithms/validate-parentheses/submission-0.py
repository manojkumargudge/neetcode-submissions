class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        seen = {')':'(','}':'{',']':'['}


        for char in s:
            if char in seen:
                if stack and stack[-1] == seen[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)

        return len(stack)==0
        