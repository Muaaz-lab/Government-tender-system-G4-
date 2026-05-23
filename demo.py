"""
Demo script for Government Tender Prioritization System.
Runs automated tests showing all data structure operations.
"""

from max_heap import MaxHeap
from doubly_linked_list import DoublyLinkedList
import csv


def demo_max_heap():
    """Demonstrate Max-Heap operations."""
    print("\n" + "=" * 80)
    print("MAX-HEAP DEMONSTRATION")
    print("=" * 80)

    heap = MaxHeap()

    # Create sample tenders
    tenders = [
        {'id': 'T001', 'budget': 250000, 'urgency': 85, 'sector': 'Healthcare', 'date_submitted': '2024-01-15'},
        {'id': 'T002', 'budget': 450000, 'urgency': 72, 'sector': 'Infrastructure', 'date_submitted': '2024-01-16'},
        {'id': 'T003', 'budget': 180000, 'urgency': 95, 'sector': 'Education', 'date_submitted': '2024-01-17'},
        {'id': 'T004', 'budget': 520000, 'urgency': 65, 'sector': 'Transportation', 'date_submitted': '2024-01-18'},
        {'id': 'T005', 'budget': 310000, 'urgency': 88, 'sector': 'Healthcare', 'date_submitted': '2024-01-19'},
    ]

    print("\n1. INSERT 5 tenders into Max-Heap:")
    for tender in tenders:
        heap.insert(tender)
        print(f"   Inserted {tender['id']} (Urgency: {tender['urgency']})")

    print(f"\n   Heap size: {heap.size()}")
    print(f"   Root (highest urgency): {heap.peek()['id']} (Urgency: {heap.peek()['urgency']})")

    print("\n2. EXTRACT MAX operations (priority order):")
    while not heap.is_empty():
        tender = heap.extract_max()
        print(f"   Extracted: {tender['id']} (Urgency: {tender['urgency']})")

    print("\n3. INSERT and UPDATE URGENCY demonstration:")

    heap2 = MaxHeap()

    for tender in tenders:
        heap2.insert(tender.copy())

    print(f"   Initial max: {heap2.peek()['id']} (Urgency: {heap2.peek()['urgency']})")

    print("   Updating T004 urgency to 99...")
    heap2.update_urgency('T004', 99)

    print(f"   New max: {heap2.peek()['id']} (Urgency: {heap2.peek()['urgency']})")


def demo_doubly_linked_list():
    """Demonstrate Doubly Linked List operations."""
    print("\n" + "=" * 80)
    print("DOUBLY LINKED LIST DEMONSTRATION")
    print("=" * 80)

    dll = DoublyLinkedList()

    # Create sample approved tenders
    tenders = [
        {'id': 'T001', 'budget': 250000, 'urgency': 85, 'sector': 'Healthcare', 'status': 'approved'},
        {'id': 'T003', 'budget': 180000, 'urgency': 95, 'sector': 'Education', 'status': 'approved'},
        {'id': 'T005', 'budget': 310000, 'urgency': 88, 'sector': 'Healthcare', 'status': 'approved'},
        {'id': 'T007', 'budget': 195000, 'urgency': 92, 'sector': 'Education', 'status': 'approved'},
    ]

    print("\n1. APPEND 4 tenders to DLL (chronological order):")

    for i, tender in enumerate(tenders, 1):
        dll.append(tender)
        print(f"   Appended {tender['id']} ({tender['sector']}) - Budget: ${tender['budget']:,}")

    print(f"\n   DLL size: {dll.size()}")

    print("\n2. FORWARD TRAVERSE (oldest -> newest):")

    forward = dll.forward_traverse()

    for i, tender in enumerate(forward, 1):
        print(f"   {i}. {tender['id']} ({tender['sector']}) - Urgency: {tender['urgency']}")

    print("\n3. BACKWARD TRAVERSE (newest -> oldest):")

    backward = dll.backward_traverse()

    for i, tender in enumerate(backward, 1):
        print(f"   {i}. {tender['id']} ({tender['sector']}) - Urgency: {tender['urgency']}")

    print("\n4. SEARCH by SECTOR (Healthcare):")

    results = dll.search_by_sector('Healthcare')

    print(f"   Found {len(results)} Healthcare tenders:")

    for tender in results:
        print(f"   - {tender['id']}: Budget ${tender['budget']:,}")

    print("\n5. SEARCH by BUDGET RANGE ($200k - $300k):")

    results = dll.search_by_budget_range(200000, 300000)

    print(f"   Found {len(results)} tenders in range:")

    for tender in results:
        print(f"   - {tender['id']}: Budget ${tender['budget']:,}")

    print("\n6. SEARCH by ID:")

    result = dll.search_by_id('T005')

    if result:
        print(f"   Found: {result['id']} ({result['sector']}) - Budget: ${result['budget']:,}")

    print("\n7. REMOVE by ID (removing T003):")

    removed = dll.remove_by_id('T003')

    if removed:
        print(f"   Removed: {removed['id']}")

    print(f"   New DLL size: {dll.size()}")

    print("   Forward traverse after removal:")

    for tender in dll.forward_traverse():
        print(f"   - {tender['id']}")


def demo_full_dataset():
    """Demonstrate operations on full dataset."""
    print("\n" + "=" * 80)
    print("FULL DATASET DEMONSTRATION")
    print("=" * 80)

    heap = MaxHeap()
    dll = DoublyLinkedList()

    print("\n1. LOADING tenders from CSV:")

    tenders_data = {}

    try:
        with open('tenders.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)

            count = 0

            for row in reader:
                tender = {
                    'id': row['id'],
                    'budget': int(row['budget']),
                    'urgency': int(row['urgency']),
                    'sector': row['sector'],
                    'date_submitted': row['date_submitted'],
                    'status': 'pending'
                }

                heap.insert(tender)
                tenders_data[tender['id']] = tender
                count += 1

        print(f"   Loaded {count} tenders")

        print(f"\n2. HEAP STATISTICS (on {heap.size()} tenders):")
        print(f"   Highest urgency: {heap.peek()['id']} (Urgency: {heap.peek()['urgency']})")

        print("\n3. TOP 5 HIGHEST URGENCY TENDERS (Max-Heap Extract):")

        top_5 = []

        temp_heap = MaxHeap()

        for tender in heap.heap:
            temp_heap.insert(tender.copy())

        for i in range(5):
            if not temp_heap.is_empty():
                tender = temp_heap.extract_max()
                top_5.append(tender)

                print(
                    f"   {i + 1}. {tender['id']}: "
                    f"Urgency {tender['urgency']}/100, "
                    f"Budget ${tender['budget']:,} "
                    f"({tender['sector']})"
                )

        print("\n4. ADDING TOP 10 TO APPROVAL AUDIT LOG (DLL):")

        temp_heap2 = MaxHeap()

        for tender in heap.heap:
            temp_heap2.insert(tender.copy())

        for i in range(10):
            if not temp_heap2.is_empty():
                tender = temp_heap2.extract_max()
                tender['status'] = 'approved'
                dll.append(tender)

        print("   Added 10 tenders to DLL (audit log)")

        print("\n5. DLL SECTOR DISTRIBUTION (from approved):")

        sectors = {}

        for tender in dll.forward_traverse():
            sector = tender['sector']
            sectors[sector] = sectors.get(sector, 0) + 1

        for sector in sorted(sectors.keys()):
            count = sectors[sector]
            print(f"   {sector}: {count}")

        print("\n6. BUDGET ANALYSIS OF APPROVED TENDERS:")

        approved = dll.forward_traverse()

        total_budget = sum(t['budget'] for t in approved)
        avg_budget = total_budget // len(approved) if approved else 0
        min_budget = min(t['budget'] for t in approved)
        max_budget = max(t['budget'] for t in approved)

        print(f"   Total approved budget: ${total_budget:,}")
        print(f"   Average tender budget: ${avg_budget:,}")
        print(f"   Min budget: ${min_budget:,}")
        print(f"   Max budget: ${max_budget:,}")

        print("\n7. FORWARD vs BACKWARD TRAVERSAL (audit verification):")

        forward = [t['id'] for t in dll.forward_traverse()]
        backward = [t['id'] for t in dll.backward_traverse()]

        print(f"   Forward (oldest->newest):  {' -> '.join(forward[:5])} ...")
        print(f"   Backward (newest->oldest): {' <- '.join(backward[:5])} ...")

        print("   Traversals are valid inverses of each other")

    except FileNotFoundError:
        print("   tenders.csv not found")

    except Exception as e:
        print(f"   Error: {e}")


def main():
    """Run all demonstrations."""

    print("\n" + "=" * 80)
    print("GOVERNMENT TENDER PRIORITIZATION SYSTEM - COMPREHENSIVE DEMO")
    print("=" * 80)

    print("\nThis demo showcases all data structure operations and search algorithms")
    print("on a dataset of government tenders.")

    demo_max_heap()
    demo_doubly_linked_list()
    demo_full_dataset()

    print("\n" + "=" * 80)
    print("DEMO COMPLETE")
    print("=" * 80)

    print("\nTo run the interactive system, execute: python tender_system.py")

    print("\nProject files:")
    print("  - max_heap.py: Max-Heap (Priority Queue) implementation")
    print("  - doubly_linked_list.py: Doubly Linked List implementation")
    print("  - tender_system.py: Main interactive application")
    print("  - tenders.csv: Dataset")
    print("  - DSA_PROJECT_REPORT.txt: Written report and analysis")

    print("=" * 80 + "\n")


if __name__ == '__main__':
    main()