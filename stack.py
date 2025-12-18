class Stack:
    def __init__(self):
        self.top = -1
        self.size = 1000
        self.arr = [0] * self.size

    def push(self, x: int) -> None:
        self.top += 1
        self.arr[self.top] = x

    def pop(self) -> int:
        if self.is_empty():
            raise IndexError("pop from empty stack")
        x = self.arr[self.top]
        self.top -= 1
        return x

    def peek(self) -> int:
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self.arr[self.top]

    def get_size(self) -> int:
        return self.top + 1

    def is_empty(self) -> bool:
        return self.top == -1

    def print_stack(self) -> None:
        if self.is_empty():
            print("Stack is empty.")
            return
        
        print("Stack elements:")
        for i in range(self.top, -1, -1):
            print(self.arr[i])

if __name__ == "__main__":
    s = Stack()

    s.push(6)
    s.push(5)
    s.print_stack()
    print("-" * 10)
    s.push(4)
    s.print_stack()
    print("-" * 10)
    print("Popped element:", s.pop())
    print("Top element:", s.peek())
    s.print_stack()