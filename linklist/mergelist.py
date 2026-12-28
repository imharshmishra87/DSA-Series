class Linklist:
    def __init__(self, val: int):
        self.val = val
        self.next = None


def traverse(head):
    while head is not None:
        print(head.val, end="")
        head = head.next


def mergelist(headA, headB):
    tempA, tempB = headA, headB
    new_node = Linklist(0)
    curr = new_node
    while tempA is not None and tempB is not None:
        if tempA.val <= tempB.val:
            curr.next = tempA
            tempA = tempA.next
        else:
            curr.next = tempB
            tempB = tempB.next
        curr = curr.next

    if tempA is not None:
        curr.next = tempB

    if tempB is not None:
        curr.next = tempB
    return new_node.next


obj = Linklist(1)
obj.next = Linklist(2)
obj.next.next = Linklist(4)

obj1 = Linklist(1)
obj1.next = Linklist(3)
obj1.next.next = Linklist(1)


head = mergelist(obj, obj1)
traverse(head)
