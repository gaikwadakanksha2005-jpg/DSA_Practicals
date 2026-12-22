class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class Queue:
    def __init__(self):
        self.front=self.rear=None
    def isEmpty(self):
        return self.front is None

    def enqueue(self,new_node):
        if self.isEmpty():
            self.rear=self.front=new_node
        else:
            self.rear.next=new_node
            self.rear=new_node

    def dequeue(self):
        if self.isEmpty():
            print("Queue Empty")
        else:
            temp=self.front
            print("dequeue data:",temp.data)
            self.front=self.front.next

    def print(self):
        temp=self.front
        while temp:
            print(temp.data)   
            temp=temp.next                     

q1=Queue()
q1.enqueue(Node(22))
q1.enqueue(Node(45))
q1.enqueue(Node(53))
q1.enqueue(Node(46))  
q1.print()
q1.dequeue()
q1.print()                                                      

# class Node:
#     def __init__(self,val):
#         self.data=val
#         self.next=None

# class Queue:
#     def __init__(self):
#         self.front=self.rear=None

#     def enqueue(self,new_node):
#         if self.rear:
#             self.rear.next=new_node
#             self.rear=new_node
#         else:
#             self.rear=self.front=new_node

#     def dequeue(self):
#         temp=self.front
#         print("Delete Node:",temp.data) 
#         self.front=self.front.next
#         if self.front==None:
#             print("Empty")
#             self.rear=None

#     def print(self):
#         temp=self.front
#         while temp:
#             print(temp.data)
#             temp=temp.next
#         print()                           
                               

# qu=Queue()
# qu.enqueue(Node(32))        
# qu.enqueue(Node(67))   
# qu.enqueue(Node(14))
# qu.print() 
# qu.dequeue()
# qu.print()
# qu.dequeue()
# qu.print()