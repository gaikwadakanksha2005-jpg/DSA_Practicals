class Node:
    def __init__(self,eid,name):
        self.left=None
        self.eid=eid
        self.name=name
        self.right=None

class BST:
    def __init__(self):
        self.root = None

    def insert(self,eid,name):
        new_node=Node(eid,name)
        if self.root is None:
            self.root=new_node
            return
        else:
            temp=self.root

            while  True:
                if eid<temp.eid:
                    if temp.left is None:
                        temp.left=new_node
                        return
                    else:
                        temp=temp.left
                elif eid>temp.eid:
                    if temp.right is None:
                        temp.right=new_node
                        return

                    else:
                        temp=temp.right
                else:
                    print("ID Exists") 
                    return

    def search(self,eid):
        temp=self.root
        while temp:
            if temp.eid == eid:
                print("Found")
                return                                      
            elif eid<temp.eid:
                temp=temp.left
            else:
                temp=temp.right
        print("Not Found")    

    def inorder(self,rt):
        if rt is None:
            return
        self.inorder(rt.left)
        print(rt.eid,rt.name)
        self.inorder(rt.right)

    def count(self,rt):
        if rt is None:
            return 0
        return (1+self.count(rt.left)
                +self.count(rt.right)) 

b=BST()
while True:
    print("1.insert:")
    print("2.search:")
  
    print("4.Display:")
    print("5.count:")
    print("6.Exit")

    ch=int(input("Enter Choice:"))

    if ch==1:
        eid=int(input("Enter eid:"))
        name=input("Enter name:")
        b.insert(eid,name)

    if ch==2:
        eid=int(input("Enter id:"))
        b.search(eid)

    if ch==4:
        print("emp details:")
        b.inorder(b.root)

    if ch==5:
        print("Emp total:", b.count(b.root))       

    if ch==6:
        print("Exit") 
        break   
    else:
        print("Invalid")    