class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

class LinkedList:
    def __init__(self):
        self.head=None

    def is_empty(self):
        return self.head==None
    
    def append(self,data):
        newNode=Node(data)  
        if self.is_empty():
            self.head=newNode   
        else:
            temp=self.head
            while temp.next!=None:
                temp=temp.next
            temp.next=newNode

    def prepend(self,data):
        if self.is_empty():
            self.append(data)
        else:
            newNode=Node(data)
            newNode.next=self.head
            self.head=newNode

    def insert(self,data,index):
            if index>self.length() or index<0:
                print("Yanlış bir indis girdiniz..!")
            else:
                if index==0 or self.is_empty():
                    self.prepend(data)
                elif index==self.length():
                    self.append(data)
                else:
                    temp=self.head
                    for i in range(index-1):
                        temp=temp.next
                    newNode=Node(data)
                    newNode.next=temp.next
                    temp.next=newNode        

    def display(self):
        if self.is_empty():
            print("Liste Boş..!")
        else:
            temp=self.head
            while temp!=None:
                print(temp.data)
                temp=temp.next

    def delete_first(self):
        if self.is_empty():
            print("Liste boş silinecek bişey yok..!")
        else:
            self.head=self.head.next

    def last_node_adress(self):
        temp=self.head
        while temp.next!=None:
            temp=temp.next
        return temp
    
    def delete_last(self):
        if self.is_empty():
            print("Liste boş silinecek bişey yok")

        else:
            temp=self.head
            if temp.next==None:
                self.head=None
            else:
                while temp.next.next!=None:
                    temp=temp.next
                temp.next=None

    def search(self,target):
        temp=self.head
        if self.is_empty():
            print("Liste Boş aranacak bişey yok..!")
            return -1
        else:
            index=0
            while temp!=None:
                if temp.data==target:
                    return index
                temp=temp.next
                index+=1
            return -1

    def length(self):
        temp=self.head
        length=0
        while temp!=None:
            temp=temp.next
            length+=1
        return length

    def reverse(self):
        reverse_list=LinkedList()
        temp=self.head
        while temp!=None:
            reverse_list.prepend(temp.data)
            temp=temp.next
        return reverse_list

    def reverse_in_place(self):
        prev=None
        current=self.head
        next_node=None

        next_node=current.next
        current.next=prev
        
    
    
        

                


liste1=LinkedList()
#liste2=LinkedList()

liste1.append(10)
liste1.append(20)
liste1.append(30)
liste1.append(40)
liste1.append(50)

liste1.prepend(5)
liste1.insert(25,2)

print("Değişimden önce liste1:")
liste1.display()

#liste2.prepend(10)
#liste2.insert(5,0)

#print(liste1.length())
#print(liste2.length())
#
#liste1.display()
#
#print(liste1.search(10))
#print(liste2.search(10))
#print(liste1.search(15))
#print(liste1.search(30))
#
#liste1.delete_first()
#liste1.delete_last()
#
#print(liste1.length())
#print(liste2.length())
#
#liste1.display()
#liste2.display()

print("\nDeğişimden sonra liste1:")
reverse_list=liste1.reverse()
reverse_list.display()