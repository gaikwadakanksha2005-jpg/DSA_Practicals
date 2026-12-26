class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Stack:
    def __init__(self):
        self.top=None

    def isEmpty(self):
        return self.top is None

    def push(self,new_node):
        new_node.next=self.top
        self.top=new_node        

    def pop(self):
        if self.isEmpty():
            print("is Empty")
        else:
            temp=self.top
            print("popped data:",temp.data)
            self.top=self.top.next
            temp=None

    def display(self):
        if self.isEmpty():
            print("Empty")
        else:
            temp=self.top
            while temp:
                print(temp.data)
                temp=temp.next
            print()

s1=Stack()
s1.push(Node(40))                                
s1.push(Node(30))                                
s1.push(Node(420))
s1.display()
s1.pop()
s1.display()                                