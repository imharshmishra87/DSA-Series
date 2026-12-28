class Linklist:
    def __init__(self, val: int):
        self.val = val
        self.next = None


def traverse(head):
    while head is not None:
        print(head.val, end="")
        head = head.next


def swapnodes(head):
    tempA = head
    tempB = head.next
    while tempA is not None or tempB.next is not None:
        tempA.next = tempB.next
        tempB.next = tempA
    return head


obj = Linklist(1)
obj.next = Linklist(2)
obj.next.next = Linklist(3)
obj.next.next.next = Linklist(4)
obj.next.next.next.next = Linklist(5)
obj.next.next.next.next.next = Linklist(6)


head = swapnodes(obj)
traverse(head)
