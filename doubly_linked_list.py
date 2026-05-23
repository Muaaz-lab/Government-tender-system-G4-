"""
Doubly Linked List implementation from scratch.
Used for approved tender audit log supporting forward and backward traversal.
"""


class Node:
    """Single node in the doubly linked list."""

    def __init__(self, tender):
        """
        Initialize a node.
        
        Args:
            tender: dict with tender information
        """
        self.tender = tender
        self.prev = None
        self.next = None

    def __repr__(self):
        return f"Node({self.tender['id']})"


class DoublyLinkedList:
    """
    A Doubly Linked List data structure supporting forward and backward traversal.
    Used to maintain chronological audit log of approved tenders.
    """

    def __init__(self):
        """Initialize empty DLL with sentinel head and tail nodes."""
        self.head = Node({'id': 'HEAD', 'status': 'sentinel'})
        self.tail = Node({'id': 'TAIL', 'status': 'sentinel'})
        self.head.next = self.tail
        self.tail.prev = self.head
        self._size = 0

    def append(self, tender):
        """
        Add a tender to the end (most recent approval).
        Time Complexity: O(1)
        
        Args:
            tender: dict with tender information
        """
        new_node = Node(tender)
        new_node.prev = self.tail.prev
        new_node.next = self.tail
        self.tail.prev.next = new_node
        self.tail.prev = new_node
        self._size += 1

    def prepend(self, tender):
        """
        Add a tender to the beginning (oldest approval).
        Time Complexity: O(1)
        
        Args:
            tender: dict with tender information
        """
        new_node = Node(tender)
        new_node.next = self.head.next
        new_node.prev = self.head
        self.head.next.prev = new_node
        self.head.next = new_node
        self._size += 1

    def insert_at_position(self, tender, position):
        """
        Insert tender at specific position (0-indexed).
        Time Complexity: O(n) in worst case
        
        Args:
            tender: dict with tender information
            position: Position to insert (0 = after head, -1 = before tail)
        """
        if position < 0 or position > self._size:
            raise IndexError(f"Position {position} out of range [0, {self._size}]")

        if position == 0:
            self.append(tender)
            return

        current = self.head.next
        for _ in range(position - 1):
            current = current.next

        new_node = Node(tender)
        new_node.prev = current
        new_node.next = current.next
        current.next.prev = new_node
        current.next = new_node
        self._size += 1

    def remove_by_id(self, tender_id):
        """
        Remove tender from list by ID.
        Time Complexity: O(n)
        
        Args:
            tender_id: ID of tender to remove
            
        Returns:
            dict: The removed tender, or None if not found
        """
        current = self.head.next
        while current != self.tail:
            if current.tender['id'] == tender_id:
                current.prev.next = current.next
                current.next.prev = current.prev
                self._size -= 1
                return current.tender
            current = current.next
        return None

    def forward_traverse(self):
        """
        Traverse list forward (chronological order).
        Time Complexity: O(n)
        
        Returns:
            list: All tenders in forward order
        """
        tenders = []
        current = self.head.next
        while current != self.tail:
            tenders.append(current.tender)
            current = current.next
        return tenders

    def backward_traverse(self):
        """
        Traverse list backward (reverse chronological order).
        Time Complexity: O(n)
        
        Returns:
            list: All tenders in reverse order
        """
        tenders = []
        current = self.tail.prev
        while current != self.head:
            tenders.append(current.tender)
            current = current.prev
        return tenders

    def search_by_id(self, tender_id):
        """
        Search for tender by ID.
        Time Complexity: O(n)
        
        Args:
            tender_id: ID to search for
            
        Returns:
            dict: Tender if found, None otherwise
        """
        current = self.head.next
        while current != self.tail:
            if current.tender['id'] == tender_id:
                return current.tender
            current = current.next
        return None

    def search_by_sector(self, sector):
        """
        Search for all tenders in a specific sector.
        Time Complexity: O(n)
        
        Args:
            sector: Sector name to search for
            
        Returns:
            list: All matching tenders
        """
        tenders = []
        current = self.head.next
        while current != self.tail:
            if current.tender['sector'] == sector:
                tenders.append(current.tender)
            current = current.next
        return tenders

    def search_by_budget_range(self, min_budget, max_budget):
        """
        Search for tenders within a budget range.
        Time Complexity: O(n)
        
        Args:
            min_budget: Minimum budget
            max_budget: Maximum budget
            
        Returns:
            list: All matching tenders
        """
        tenders = []
        current = self.head.next
        while current != self.tail:
            budget = current.tender['budget']
            if min_budget <= budget <= max_budget:
                tenders.append(current.tender)
            current = current.next
        return tenders

    def size(self):
        """Return number of tenders in list."""
        return self._size

    def is_empty(self):
        """Check if list is empty."""
        return self._size == 0

    def get_at_position(self, position):
        """
        Get tender at specific position.
        Time Complexity: O(n)
        
        Args:
            position: Position (0-indexed)
            
        Returns:
            dict: Tender at position, or None if out of range
        """
        if position < 0 or position >= self._size:
            return None

        if position < self._size // 2:
            current = self.head.next
            for _ in range(position):
                current = current.next
        else:
            current = self.tail.prev
            for _ in range(self._size - position - 1):
                current = current.prev

        return current.tender

    def __repr__(self):
        """String representation of DLL."""
        return f"DoublyLinkedList({self._size} tenders)"

    def __len__(self):
        """Length operator."""
        return self._size
