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
