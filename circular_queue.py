class Queue:
    def __init__(self):
        self.start=-1
        self.end=-1
        self.currsize=0
        self.maxsize=16
        self.arr= [0]* self.maxsize

    def push(self, x):
        if(self.currsize==self.maxsize):
            print("queue is full cant enter element\n")
            exit(1)
        if(self.end==-1):
            self.start=0
            self.end=0
        else:
            self.end+=1

        self.arr[self.end]=x
        self.currsize+=1
        print("element pushed is: ", self.arr[self.end])

    def pop(self):
        if self.start==-1:
            print("qu")