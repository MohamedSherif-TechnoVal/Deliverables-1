class Stack:
    def __init__(self):
        self.data = []
    
    def push(self, value):
        self.data.append(value)
    
    def pop(self):
        if self.is_empty():
            return "nothing to pop"
        return self.data.pop()
    
    def top(self):
        if self.is_empty():
            return "stack is empty"
        return self.data[-1]
    
    def is_empty(self):
        return len(self.data) == 0
    
    def size(self):
        return len(self.data)


class Queue:
    def __init__(self):
        self.data = []
    
    def enqueue(self, value):
        self.data.append(value)
    
    def dequeue(self):
        if self.is_empty():
            return "nothing to dequeue"
        return self.data.pop(0)
    
    def first(self):
        if self.is_empty():
            return "queue is empty"
        return self.data[0]
    
    def is_empty(self):
        return len(self.data) == 0
    
    def size(self):
        return len(self.data)


st = Stack()
st.push(10)
st.push(20)
st.push(30)
print(st.top())
print(st.pop())
print(st.size())

qu = Queue()
qu.enqueue("a")
qu.enqueue("b")
qu.enqueue("c")
print(qu.first())
print(qu.dequeue())
print(qu.size())