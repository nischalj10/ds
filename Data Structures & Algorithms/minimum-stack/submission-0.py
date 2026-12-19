# gotta implement a linked list so that push can happen in O(1) time. how will getMin() happen in O(1) - i guess while pushing just maintain a pointer to minimum

class MinStack:

    def __init__(self):
        self.stack = []
        self.minKey = None
        

    def push(self, val: int) -> None:
        if len(self.stack) == 0:
            # first element
            self.stack.append(val)
            self.minKey = [0]
            # print(f"stack = {self.stack}")
            return
        else:
            self.stack.append(val)
            # print(f"stack = {self.stack}")
            if val < self.stack[self.minKey[-1]]:
                self.minKey.append(len(self.stack) - 1)
                # print(f"minKey updated = {self.minKey[-1]}")
            
            return

    def pop(self) -> None:
        # if last element was the minikey - update it
        if self.minKey[-1] == len(self.stack) - 1:
            # last element was the minKey, pop minKey as well 
            self.minKey.pop()
            return self.stack.pop()
        else:
            return self.stack.pop()
        

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        # print(f"minKey = {self.minKey[-1]}")
        # print(f"returning min element = {self.stack[self.minKey[-1]]}")
        return self.stack[self.minKey[-1]]
        
