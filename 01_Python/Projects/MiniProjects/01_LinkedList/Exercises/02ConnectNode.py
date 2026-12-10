class Node:
    def __init__(self,data):
        self.data=data
        self.next=None

node1=Node(10)
node2=Node(20)
node3=Node(30)
node4=Node(40)
node5=Node(50)

node1.next=node2
node2.next=node3
node3.next=node4
node4.next=node5

print("Node1 data:",node1.data)
print("Node1 next:",node1.next)
print("Node2 data:",node2.data)#node1.next.data
print("Node2 next:",node2.next)
print("Node3 data:",node3.data)#node1.next.next.data
print("Node3 next:",node3.next)
print("Node4 data:",node4.data)#node1.next.next.next.data
print("Node4 next:",node4.next)
print("Node5 data:",node5.data)#node1.next.next.next.next.data
print("Node5 next:",node5.next)