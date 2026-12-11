class LinkedListNode:
    def __init__(self, content: str, next: LinkedListNode | None):
        self.content = content
        self.next = next


class LinkedList:
    def __init__(self):
        self.head: LinkedListNode = None

    def append_node(self, node: LinkedListNode):
        """
        Okay, so we need to reach the end of the linked list. We do this by creating a temporary node and running through the head, starting from the head and getting the next node to the temporary.

        Okay, so we have a temporary node which which is next, the next pointer of which is on head slash next.

        So I don't quite get how we get to the to the end. So we have a head which has a next. Next.
        """
        runner = LinkedListNode(content=None, next=self.head)

        while runner is not None:
            ...

    def remove_node(self, content: str): ...
