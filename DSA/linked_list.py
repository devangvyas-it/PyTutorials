class Node:
    # Store a value and a reference to the next node.
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    # An empty list has no head node.
    def __init__(self):
        self.head = None

    # Add a new node at the front of the list.
    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    # Add a new node at the end of the list.
    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            return

        current = self.head
        while current.next:
            current = current.next

        current.next = new_node

    # Print every value from the head to the end.
    def display(self):
        current = self.head
        items = []

        while current:
            items.append(str(current.data))
            current = current.next

        print(" -> ".join(items) + " -> None")

    # Return True if the target is in the list, otherwise False.
    def search(self, target):
        current = self.head

        while current:
            if current.data == target:
                return True
            current = current.next

        return False

    # Remove the first node whose data matches the target.
    def delete(self, target):
        if self.head is None:
            return

        # If the head matches, advance the head to the next node.
        if self.head.data == target:
            self.head = self.head.next
            return

        # Look one node ahead so the current node can skip the target.
        current = self.head
        while current.next:
            if current.next.data == target:
                current.next = current.next.next
                return
            current = current.next


if __name__ == "__main__":
    ll = LinkedList()

    ll.append(10)
    ll.append(20)
    ll.append(30)
    ll.prepend(5)
    ll.display()

    print(ll.search(20))
    print(ll.search(99))

    ll.delete(10)
    ll.display()
