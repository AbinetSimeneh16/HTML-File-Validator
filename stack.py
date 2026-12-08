class Stack:
    def __init__(self):
        self.tags=[]
    def push(self,tag):
        self.tags.append(tag)
    def pop(self):
        if self.is_empty():
            return None
        return self.tags.pop()
    def peek(self):
        if self.is_empty():
            return None
        return self.tags[-1]
    def is_empty(self):
        return len(self.tags)==0
# Test the stack logic
stack=Stack()
stack.push("hello")
stack.push("hi")
stack.push("Abinet")
print("the top element is:", stack.peek())
print("the removed element is:", stack.pop())
print(" the top element after removal is:", stack.peek())
print("check whether the stack is empty:",stack.is_empty())
    