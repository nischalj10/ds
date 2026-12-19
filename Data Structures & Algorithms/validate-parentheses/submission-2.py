from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        # we will push every opening bracket onto a stack and when
        # we encounter a closing bracket - we will see if it matches the
        # popped bracket. if yes - continue. else return false

        # will use deque to simulate a stack

        opening_braces = ('(', '{', '[')
        closing_braces = (')', '}', ']')
        match = {
            ')' : '(',
            '}' : '{',
            ']' : '['
        }

        stack = deque()

        for ch in s:
            print(f"ch = {ch}")
            if ch in opening_braces:
                stack.appendleft(ch)
                # print(f"stack = {stack}")
            elif ch in closing_braces:
                if len(stack) > 0 and match[ch] == stack[0]:
                    # valid
                    stack.popleft()
                    continue
                else:
                    # invalid
                    return False
        
        return len(stack) == 0

        