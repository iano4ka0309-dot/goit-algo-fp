class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def reverse(self):
        prev = None
        curr = self.head
        while curr:
            next_node = curr.next
            curr.next = prev
            prev = curr
            curr = next_node
        self.head = prev

    def sort(self):
        if not self.head:
            return
        sorted_head = None
        curr = self.head
        while curr:
            next_node = curr.next
            if not sorted_head or sorted_head.data >= curr.data:
                curr.next = sorted_head
                sorted_head = curr
            else:
                temp = sorted_head
                while temp.next and temp.next.data < curr.data:
                    temp = temp.next
                curr.next = temp.next
                temp.next = curr
            curr = next_node
        self.head = sorted_head

    def print_list(self):
        curr = self.head
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")

def merge_sorted_lists(l1, l2):
    dummy = Node(0)
    curr = dummy
    a, b = l1.head, l2.head
    while a and b:
        if a.data <= b.data:
            curr.next = a
            a = a.next
        else:
            curr.next = b
            b = b.next
        curr = curr.next
    curr.next = a or b
    result = LinkedList()
    result.head = dummy.next
    return result

ll = LinkedList()
for v in [3, 1, 4, 1, 5]:
    ll.insert(v)
print("Оригінал:"); ll.print_list()
ll.reverse()
print("Реверс:"); ll.print_list()
ll.sort()
print("Сортування:"); ll.print_list()

l1, l2 = LinkedList(), LinkedList()
for v in [1, 3, 5]: l1.insert(v)
for v in [2, 4, 6]: l2.insert(v)
l1.sort(); l2.sort()
merged = merge_sorted_lists(l1, l2)
print("Злиття:"); merged.print_list()