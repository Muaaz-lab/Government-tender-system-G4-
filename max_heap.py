"""
Max-Heap implementation from scratch.
Used for Priority Queue to surface highest urgency tenders.
"""


class MaxHeap:
    """
    A Max-Heap data structure where parent >= children.
    Used to maintain tenders prioritized by urgency score.
    """

    def __init__(self):
        """Initialize empty heap and metadata."""
        self.heap = []
        self.heap_map = {}  # Maps tender_id to index for O(1) lookup

    def _parent(self, index):
        """Get parent index."""
        return (index - 1) // 2

    def _left_child(self, index):
        """Get left child index."""
        return 2 * index + 1

    def _right_child(self, index):
        """Get right child index."""
        return 2 * index + 2

    def _swap(self, i, j):
        """Swap two elements and update the map."""
        self.heap[i], self.heap[j] = self.heap[j], self.heap[i]
        self.heap_map[self.heap[i]['id']] = i
        self.heap_map[self.heap[j]['id']] = j

    def _heapify_up(self, index):
        """Move element up until max-heap property restored."""
        while index > 0:
            parent_idx = self._parent(index)
            if self.heap[index]['urgency'] > self.heap[parent_idx]['urgency']:
                self._swap(index, parent_idx)
                index = parent_idx
            else:
                break

    def _heapify_down(self, index):
        """Move element down until max-heap property restored."""
        smallest = index
        left = self._left_child(index)
        right = self._right_child(index)

        if left < len(self.heap) and self.heap[left]['urgency'] > self.heap[smallest]['urgency']:
            smallest = left

        if right < len(self.heap) and self.heap[right]['urgency'] > self.heap[smallest]['urgency']:
            smallest = right

        if smallest != index:
            self._swap(index, smallest)
            self._heapify_down(smallest)

    def insert(self, tender):
        """
        Insert a tender into the heap.
        Time Complexity: O(log n)
        
        Args:
            tender: dict with keys {id, budget, urgency, sector, date_submitted}
        """
        self.heap.append(tender)
        self.heap_map[tender['id']] = len(self.heap) - 1
        self._heapify_up(len(self.heap) - 1)

    def extract_max(self):
        """
        Extract and return the tender with highest urgency.
        Time Complexity: O(log n)
        
        Returns:
            dict: The tender with maximum urgency, or None if heap empty
        """
        if not self.heap:
            return None

        max_tender = self.heap[0]
        del self.heap_map[max_tender['id']]

        if len(self.heap) > 1:
            self.heap[0] = self.heap.pop()
            self.heap_map[self.heap[0]['id']] = 0
            self._heapify_down(0)
        else:
            self.heap.pop()

        return max_tender

    def peek(self):
        """
        View the tender with highest urgency without removing.
        Time Complexity: O(1)
        
        Returns:
            dict: The tender with maximum urgency, or None if heap empty
        """
        return self.heap[0] if self.heap else None

    def size(self):
        """Return number of tenders in heap."""
        return len(self.heap)

    def is_empty(self):
        """Check if heap is empty."""
        return len(self.heap) == 0

    def update_urgency(self, tender_id, new_urgency):
        """
        Update urgency score of a tender and re-heapify.
        Time Complexity: O(log n)
        
        Args:
            tender_id: ID of tender to update
            new_urgency: New urgency score (0-100)
        """
        if tender_id not in self.heap_map:
            raise ValueError(f"Tender {tender_id} not found in heap")

        idx = self.heap_map[tender_id]
        old_urgency = self.heap[idx]['urgency']
        self.heap[idx]['urgency'] = new_urgency

        if new_urgency > old_urgency:
            self._heapify_up(idx)
        else:
            self._heapify_down(idx)

    def get_all_sorted(self):
        """
        Return all tenders sorted by urgency (highest first).
        Time Complexity: O(n log n)
        
        Returns:
            list: Tenders sorted in descending urgency order
        """
        sorted_tenders = []
        temp_heap = MaxHeap()

        # Copy all tenders to temporary heap
        for tender in self.heap:
            temp_heap.insert(tender.copy())

        # Extract all in order
        while not temp_heap.is_empty():
            sorted_tenders.append(temp_heap.extract_max())

        return sorted_tenders

    def __repr__(self):
        """String representation of heap."""
        return f"MaxHeap({len(self.heap)} tenders, max_urgency={self.peek()['urgency'] if self.heap else 'empty'})"
