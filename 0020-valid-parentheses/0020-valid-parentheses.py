from collections import deque

class Solution:
    def isValid(self, s: str) -> bool:
        stack = deque()
        pairs = {")": "(", "]": "[", "}": "{"}

        for c in s:
            # Push opening brackets onto the stack
            if c in "([{":
                stack.append(c)
            
            # When we see a closing bracket, check the top of the stack
            elif c in ")]}":
                if not stack or stack.pop() != pairs[c]:
                    return False
        # If the stack is empty at the end, every opener had a matching closer
        return len(stack) == 0