# #priority Queue
# class Node:
#     def __init__(self,value,pr):
#         self.data=value
#         self.priority=pr
#         self.next=None

# class PriorityQueue:    
#     def __init__(self):
#         self.front=None

#     def isEmpty(self):
#         return True if self.front==None else False

#     def enqueue(self,new_node):
#         if self.isEmpty()==True:
#             self.front=new_node
#             return
#         else:
#             if self.front.priority>new_node.priority:
#                 new_node.next=self.front
#                 self.front=new_node
#                 return
#             else:
#                 temp=self.front
#                 while temp.next:
#                     if new_node.priority<=temp.next.priority:
#                         break
#                     temp=temp.next
#                 new_node.next=temp.next
#                 temp.next=new_node
#                 return

#     def dequeue(self):
#         if self.isEmpty()==True:
#             return
#         else:
#             self.front=self.front.next  
#             return 

#     def printdata(self):
#         if self.isEmpty()==True:
#             return "queue is empty"
#         else:
#             temp=self.front
#             while temp:
#                 print(temp.data,end=" ")
#                 temp=temp.next
#             print()

# pq=PriorityQueue()
# pq.enqueue(Node(20,4))
# pq.enqueue(Node(4,2))
# pq.enqueue(Node(55,1))
# pq.enqueue(Node(67,3))
# pq.printdata()
# #pq.dequeue()                                   


# #BST

# # class Node:
# #     def __init__(self,value):
# #         self.left=None
# #         self.data=value
# #         self.right=None

# # class BST:
# #     def __init__(self):
# #         self.root=None
# #         self.lcnt=0
# #         self.cnt=0

# #     def insert(self,new_node):
# #         if self.root is None:
# #             self.root=new_node
# #         else:
# #             temp=self.root
# #             while True:
# #                 if new_node.data<temp.data:
# #                     if temp.left is None:
# #                         temp.left=new_node
# #                         return
# #                     else:
# #                         temp=temp.left
# #                 else:
# #                     if temp.right is None:
# #                         temp.right=new_node
# #                         return
# #                     else:
# #                         temp=temp.right

# #     def inorder(self,rt):
# #         if rt is None:
# #             return
# #         else:
# #             self.inorder(rt.left)
# #             print(rt.data,end=" ")
# #             if rt.left is None and rt.right is None:
# #                 self.cnt+=1
# #             if rt.right is not None or rt.right is not None:
# #                 self.lcnt+=1
# #             self.inorder(rt.right)

# #     def preorder(self,rt):
# #         if rt is None:
# #             return
# #         else:
# #             print(rt.data,end=" ")
# #             self.preorder(rt.left)
# #             self.preorder(rt.right)

# #     def postorder(self,rt):
# #         if rt is None:
# #             return
# #         else:
# #             self.postorder(rt.left)
# #             self.postorder(rt.right)
# #             print(rt.data,end=" ")  

# #     def findminmax(self,rt):
# #         temp=rt
# #         while temp.left:
# #             temp=temp.left
# #         print("\n min :",rt.data)
# #         temp=rt
# #         while temp.right:
# #             temp=temp.right
# #         print("\n max:",rt.data)

# #     def search(self,key):
# #         temp=self.root
# #         while temp:
# #             if temp.data==key:
# #                 return True
# #             elif key<temp.data:
# #                 temp=temp.left
# #             else:
# #                 temp=temp.right
# #             return False        

# # b1=BST()
# # b1.insert(Node(100))                       
# # b1.insert(Node(54))                       
# # b1.insert(Node(120))                       
# # b1.insert(Node(300))                       
# # b1.insert(Node(340))                       
# # b1.insert(Node(134))  
# # print("\n Inorder:",end=" ")
# # b1.inorder(b1.root)
# # print("\n Preorder:",end=" ")
# # b1.preorder(b1.root)
# # print("\n Postorder:",end=" ")
# # b1.postorder(b1.root)
# # print("\nNo of Non leaf nodes: ",b1.cnt)
# # print("\n No of leap node:",b1.lcnt)
# # print("\nPreorder: ")
# # b1.findminmax(b1.root)                   
# # if b1.search(100):
# #     print("Found")
# # else:
# #     print("Not Found")    
