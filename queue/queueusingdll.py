class DoublyLinklist:
    def __init__(self, val: int):
        self.val = val
        self.next = None
        self.prev = None


class Queue:
    def enqueue(self, head, val: int):
        data = DoublyLinklist(val)
        if head is None:
            return data
        temp = head
        while temp.next is not None:
            temp = temp.next
        temp.next = data
        data.prev = temp
        return head

    def dequeue(self, head):
        if head is None or head.next is None:
            return None
        val = head.val
        head = head.next
        head.prev = None
        return f"The front element of the stack is : {val}"

    def traverse(self, head):
        temp = head
        while temp is not None:
            print(temp.val)
            temp = temp.next

    def size(self, head):
        count = 0
        temp = head
        while temp is not None:
            count += 1
            temp = temp.next
        return f"The size of the stack is : {count}"

    def peek(self, head):
        return f"Peek Element is : {head.val}"


obj = Queue()
h1 = obj.enqueue(None, 85)
h2 = obj.enqueue(h1, 69)
h3 = obj.enqueue(h2, 78)
h4 = obj.enqueue(h3, 36)
h5 = obj.enqueue(h4, 45)

print(obj.dequeue(h5))
h6 = obj.enqueue(h5, 345)
print(obj.peek(h6))
print(obj.size(h6))

print(obj.traverse(h6))
