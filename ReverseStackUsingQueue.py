# # class Node:
# #     def __init__(self,val):
# #         self.data=val
# #         self.next=None

# # class stack:
# #     def __init__(self):
# #         self.top=None

# #     def isEmpty(self):
# #         return self.top is None

# #     def push(self,new_node):
# #         if self.isEmpty():
# #             self.top=new_node
# #         else:
# #             new_node.next=self.top
# #             self.top=new_node

# #     def pop(self):
# #         if self.isEmpty():
# #             print("Empty stack")
# #         else:
# #             temp=self.top
# #             popped_data=temp.data
# #             self.top=self.top.next
# #             return popped_data

# #     def print(self):
# #         temp=self.top
# #         while temp:
# #             print(temp.data,end="->")
# #             temp=temp.next
# #         print()


# # class Node:
# #     def __init__(self,val):
# #         self.data=val
# #         self.next=None

# class Queue:
#     def __init__(self):
#         self.front=self.rear=None
#     def isEmpty(self):
#         return self.front is None

#     def enqueue(self,new_node):
#         if self.isEmpty():
#             self.rear=self.front=new_node
#         else:
#             self.rear.next=new_node
#             self.rear=new_node

#     def dequeue(self):
#         if self.isEmpty():
#             print("Queue Empty")
#         else:
#             temp=self.front
#             dequeued_data=temp.data
#             #print("dequeue data:",temp.data)
#             self.front=self.front.next
#             return dequeued_data
            

#     def print(self):
#         temp=self.front
#         while temp:
#             print(temp.data,end=" ")   
#             temp=temp.next 
#         print()       


# def reversed_stack(s1):
#     print("reverse stack using queue:")
#     q1=Queue() 
#     while not s1.isEmpty():
#         q1.enqueue(Node(s1.pop()))
#     while not q1.isEmpty():
#         s1.push(Node(q1.dequeue()))

       
#     s1.print()                 
                    
# s=stack()
# s1=stack()
# s.push(Node(20))
# s.push(Node(30))
# s.push(Node(40))
# s.push(Node(60))
# s.print()

# s.pop()
# s.print()
# reversed_stack(s)










class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class stack:
    def __init__(self):
        self.top=None
    def isEmpty(self):
        return self.top is None
    def push(self,new_node):
        if self.isEmpty():
            self.top=new_node
        else:
            new_node.next=self.top
            self.top=new_node

    def pop(self):
        if self.isEmpty():
            print("Stack is Empty")
        else:
            temp=self.top
            popped_data=temp.data
            self.top=self.top.next
            return popped_data

    def print(self):
        temp=self.top
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print(None)

class Queue:
    def __init__(self):
        self.front=self.rear= None
    def isEmpty(self):
        return self.front is None

    def enqueue(self,new_node):
        if self.isEmpty():
            self.front=self.rear=new_node
        else:
            self.rear.next=new_node
            self.rear=new_node

    def dequeue(self):
        if self.isEmpty():
            print("Queue is Empty")
        else:
            temp=self.front
            dequeued_data=temp.data
            self.front=self.front.next
            return dequeued_data              
    
    def print(self):
        temp=self.front
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print(None)

def reversed_stack(s1):
    print("Reversed Stack using queue:")
    q1=Queue()
    while not s1.isEmpty():
        q1.enqueue(Node(s1.pop())) 
    while not q1.isEmpty():
        s1.push(Node(q1.dequeue()))
    print("Queue is Reversed:") 
    s1.print()

s=stack()
s.push(Node(20))                      
s.push(Node(23)) 
s.push(Node(45)) 
s.push(Node(25)) 
s.push(Node(94)) 
s.print()
s.pop()
s.print()
reversed_stack(s)