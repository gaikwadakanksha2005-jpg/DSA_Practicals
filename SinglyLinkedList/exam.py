
# Singly Linked List - All Operations

class Node:
    def __init__(self,val):
        self.data=val
        self.next=None


class LinkedList:
    def __init__(self):
        self.head=None

    # 1. Insert at beginning
    def insert(self,new_node):
        new_node.next=self.head
        self.head=new_node

    # 2. Append at end
    def append(self,new_node):
        if self.head is None:
            self.head=new_node
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=new_node

    # 3. Delete node
    def delete(self,val):
        if self.head is None:
            print("List is Empty")
            return
        if self.head.data==val:
            self.head=self.head.next
            return
        temp=self.head
        while temp.next:
            if temp.next.data==val:
                temp.next=temp.next.next
                return
            temp=temp.next
        print("Node not found")

    # 4. Count nodes
    def count(self):
        cnt=0
        temp=self.head
        while temp:
            cnt+=1
            temp=temp.next
        print("Total Nodes:",cnt)

    # 5. Sum of nodes
    def sum(self):
        total=0
        temp=self.head
        while temp:
            total=total+temp.data
            temp=temp.next
        print("Sum:",total)

    # 6. Traverse / Display
    def traverse(self):
        temp=self.head
        while temp:
            print(temp.data,end="->")
            temp=temp.next
        print("None")

    # 7. Insert at specific position (1-based)
    def insertSpe(self,new_node,pos):
        temp=self.head
        cnt=1

        if pos==1:
            new_node.next=self.head
            self.head=new_node
            return

        while temp and cnt<pos-1:
            temp=temp.next
            cnt+=1

        if temp is None:
            print("Invalid Position")
        else:
            new_node.next=temp.next
            temp.next=new_node

    # 8. Concatenate two linked lists
    def concate(self,l2):
        if self.head is None:
            self.head=l2.head
        else:
            temp=self.head
            while temp.next:
                temp=temp.next
            temp.next=l2.head

    # 9. Reverse linked list
    def reverse(self):
        prev=None
        curr=self.head

        while curr:
            next_node=curr.next
            curr.next=prev
            prev=curr
            curr=next_node

        self.head=prev


# Main Program

l1=LinkedList()

l1.append(Node(10))
l1.append(Node(20))
l1.append(Node(30))

print("Original List:")
l1.traverse()

print("\nInsert:")
l1.insert(Node(5))
l1.traverse()

print("\nAppend:")
l1.append(Node(40))
l1.traverse()
  
print("\nDelete:")
l1.delete(20)
l1.traverse()

print("\nCount:")
l1.count()

print("\nSum:")
l1.sum()

print("\nInsert Specific Position:")
l1.insertSpe(Node(15),3)
l1.traverse()

print("\nSecond Linked List:")
l2=LinkedList()
l2.append(Node(50))
l2.append(Node(60))
l2.traverse()

print("\nConcatenate:")
l1.concate(l2)
l1.traverse()

print("\nReverse:")
l1.reverse()
l1.traverse()
