class Solution:
    def resultingString(self, s: str) -> str:
        stack = []
        for v in s:
            val = ord(v) - 96
            if not stack:
                stack.append(val)
                continue
            if abs(stack[-1] - val) == 1 or ((stack[-1] == 26) and (val == 1)) or ((val == 26) and (stack[-1] == 1)):
                stack.pop()
            else:
                stack.append(val)
        r = ""
        for x in stack:
            r += chr(x + 96)
        return r