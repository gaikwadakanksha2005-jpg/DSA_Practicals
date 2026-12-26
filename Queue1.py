class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Queue:
    def __init__(self):
        self.front=self.rear=None

    def enqueue(self,new_node):
        if self.rear:
            self.rear.next=new_node
            self.rear=new_node
        else:
            self.front=self.rear=new_node

    def dequeue(self):
        if self.front is None:
            print("Empty")
        else:
            temp=self.front
            print("delete node:",temp.data) 
            self.front=self.front.next

    def display(self):
        temp=self.front
        while temp:
            print(temp.data)
            temp=temp.next
        print(" ")

q=Queue()
q.enqueue(Node(10)) 
q.enqueue(Node(20))    
q.enqueue(Node(30))
q.display()
q.dequeue()
q.display()                                                 