class Node:
    def __init__(self,val):
        self.left=None
        self.data=val
        self.right=None

class BST:
    cnt=0
    lcnt=0
    def __init__(self):
        self.root=None
         

    def insert(self,new_node):
        if self.root is None:
            self.root=new_node
            return
        else:
            temp=self.root
            while True:
                if new_node.data<temp.data:
                    if temp.left is None:
                        temp.left=new_node
                        return 
                    else:
                        temp=temp.left
                else:        
                    if temp.right is None:
                        temp.right= new_node
                        return 
                    else:
                        temp=temp.right       

    def inorder(self,rt):
        if rt is None:
            return
        else:
            self.inorder(rt.left) 
            print(rt.data,end=" ")
            
            self.inorder(rt.right)    

    def count(self, rt):
        if rt is None:
            return 
        else:
            self.count(rt.left)
            self.cnt+=1
            self.count(rt.right)
            self.lcnt+=1

    def preorder(self,rt):
        if rt is None:
            return
        else:
            print(rt.data,end=" ")
            self.preorder(rt.left)
            self.preorder(rt.right)

    def postorder(self,rt):
        if rt is None:
            return
        else:
            self.postorder(rt.left)
            self.postorder(rt.right)
            print(rt.data,end=" ")

    def findminmax(self,rt):
        temp=rt
        while temp.left:
            temp=temp.left
        print("\n Min Node:",temp.data)       

        temp=rt
        while temp.right :
            temp= temp.right
        print("\n Max Node",temp.data)   

    def search(self,key):
            temp=self.root
            while temp:
                if temp.data==key:
                    return True
                elif key<temp.data:
                    temp=temp.left
                else:
                    temp=temp.right
            return False          

b1=BST()
n = int(input("Enter number of nodes: "))

for i in range(n):
    val = int(input("Enter node value: "))
    b1.insert(Node(val))

print("\nInorder:")
b1.inorder(b1.root)

print("\nPreorder:")
b1.preorder(b1.root)

print("\nPostorder:")
b1.postorder(b1.root)

b1.findminmax(b1.root)

# Count left subtree
b1.count(b1.root.left)
print("\nTotal no of nodes in left subtree:", b1.cnt)

# Count right subtree
b1.cnt = 0
b1.lcnt = 0
b1.count(b1.root.right)
print("Total no of nodes in right subtree:", b1.cnt)

key = int(input("\nEnter element to search: "))

if b1.search(key):
    print("Found")
else:
    print("Not found")
