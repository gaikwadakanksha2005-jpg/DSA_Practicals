
class Node:
    def __init__(self,val):
        self.data=val
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None
    def append(self,new_node):
        if self.head==None:
            self.head=new_node
            new_node.next=self.head
        else:
            temp=self.head
            while (temp.next!=self.head):
                temp=temp.next
            temp.next=new_node
            new_node.next=self.head

    def insert(self,new_node,pos):
        if pos==1:
            temp=self.head
            while(temp.next!=self.head):
                temp=temp.next
            new_node.next=self.head
            self.head=new_node
            temp.next=self.head
        else:
            p=1
            temp=self.head
            while(p!=pos-1):
                temp=temp.next
                p+=1
            new_node.next=temp.next
            temp.next=new_node

    def delete(self,val):
        temp=self.head
        prev=0
        if temp.data==val:
            while (temp.next!=self.head):
                temp=temp.next
            self.head=self.head.next
            temp.next=self.head
        else:
            while(temp.next!=val):
                prev=temp                                   
                temp=temp.next
                if temp==self.head:
                    print("not found")
                    return
                prev.next=temp.next
                temp=None

    def print(self):
        print("list element:")
        temp=self.head
        while True:
            print(temp.data)
            temp=temp.next
            if temp==self.head:
                break                


list=LinkedList()
n1=Node(10)
n2=Node(20)
n3=Node(30)
list.append(n1)
list.append(n2)
list.append(n3)
list.append(Node(40))
list.print()
list.insert(Node(38),1)
list.print
list.delete(30)
list.print()






# class Node:
#     def __init__(self,val):
#         self.data=val
#         self.next=None

# class LinkedList:
#     def __init__(self):
#         self.head=None
#     def append(self,new_node) :
#         if self.head==None:
#             self.head=new_node
#             new_node.next=self.head
#         else:     
#             temp=self.head
#             while(temp.next!=self.head):
#                 temp=temp.next
#             temp.next=new_node  #append new node
#             new_node.next=self.head

#     def insert(self,new_node,pos):
#         if pos==1:   #insert node at first position
#             temp=self.head
#             while(temp.next!=self.head): #find the last 
#                 temp=temp.next
#             new_node.next=self.head
#             self.head = new_node
#             temp.next=self.head
           
#         else:  #inseeting from 2nd to last position
#             p = 1
#             temp=self.head
#             while (p != pos - 1 ):
#                 temp = temp.next
#                 p += 1
#             new_node.next = temp.next
#             temp.next = new_node

#     def  delete(self,value):
#         temp=self.head
#         prev=None
#         if temp.data==value:
#             while(temp.next!=self.head):
#                 temp=temp.next
#             self.head=self.head.next
#             temp.next=self.head         
#         else:
#             while(temp.data!=value and temp):
#                 prev=temp
#                 temp=temp.next
#                 if temp==self.head:
#                     print("Value is not present to list")
#                     return 
#             prev.next=temp.next
#             temp=None      
           

#     def print(self):   
#         print()
#         print("List Element:")
#         temp=self.head
#         while(True):
#             print(temp.data,end="->")
#             temp=temp.next
#             if temp==self.head:
#                 break

# list=LinkedList()
# n1=Node(10)
# n2=Node(20)
# n3=Node(30)
# list.append(n1)
# list.append(n2)
# list.append(n3)
# list.append(Node(40))
# list.print()
# list.insert(Node(38),1)
# list.print
# list.delete(30)
# list.print()
