"""
Government Tender Prioritization System
Main application with interactive CLI menu.

This system prioritizes government tenders using:
- Max-Heap: Surfaces highest urgency tenders in O(log n) time
- Doubly Linked List: Maintains chronological audit log with O(n) traversal
"""

import csv
from datetime import datetime
from max_heap import MaxHeap
from doubly_linked_list import DoublyLinkedList


class TenderSystem:
    """Core tender management system."""

    def __init__(self):
        """Initialize the system with priority queue and audit log."""
        self.priority_queue = MaxHeap()
        self.audit_log = DoublyLinkedList()
        self.all_tenders = {}  # For quick lookup
        self.rejected_tenders = []
        self.processed_count = 0

    def load_tenders_from_csv(self, filename):
        """
        Load tenders from CSV file.
        Expected columns: id, budget, urgency, sector, date_submitted
        
        Args:
            filename: Path to CSV file
            
        Returns:
            int: Number of tenders loaded
        """
        try:
            with open(filename, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                count = 0
                for row in reader:
                    tender = {
                        'id': row['id'].strip(),
                        'budget': int(row['budget']),
                        'urgency': int(row['urgency']),
                        'sector': row['sector'].strip(),
                        'date_submitted': row['date_submitted'].strip(),
                        'status': 'pending'
                    }
                    
                    # Validate urgency score
                    if not (0 <= tender['urgency'] <= 100):
                        print(f"  Tender {tender['id']}: urgency out of range, skipped")
                        continue

                    self.priority_queue.insert(tender)
                    self.all_tenders[tender['id']] = tender
                    count += 1

                return count

        except FileNotFoundError:
            print(f" File not found: {filename}")
            return 0
        except Exception as e:
            print(f" Error loading CSV: {e}")
            return 0

    def view_next_urgent(self):
        """View the next tender to be processed (highest urgency)."""
        tender = self.priority_queue.peek()
        if tender:
            self._print_tender(tender, "NEXT PRIORITY")
        else:
            print(" No tenders in queue")

    def approve_tender(self):
        """Approve and process the highest urgency tender."""
        tender = self.priority_queue.extract_max()
        if tender:
            tender['status'] = 'approved'
            tender['approval_date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            self.audit_log.append(tender)
            self.processed_count += 1
            print(f"\n TENDER APPROVED: {tender['id']}")
            self._print_tender(tender, "APPROVED")
        else:
            print(" No tenders to approve")

    def reject_tender(self):
        """Reject the highest urgency tender (moves to next)."""
        tender = self.priority_queue.extract_max()
        if tender:
            tender['status'] = 'rejected'
            tender['rejection_date'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
            self.rejected_tenders.append(tender)
            print(f"\n TENDER REJECTED: {tender['id']}")
            self._print_tender(tender, "REJECTED")
        else:
            print(" No tenders to reject")

    def update_urgency(self):
        """Update urgency score of a pending tender."""
        tender_id = input("Enter Tender ID to update: ").strip()
        
        if tender_id not in self.all_tenders:
            print(f" Tender {tender_id} not found")
            return

        tender = self.all_tenders[tender_id]
        if tender['status'] != 'pending':
            print(f" Cannot update {tender['status']} tender")
            return

        try:
            new_urgency = int(input("Enter new urgency score (0-100): "))
            if not (0 <= new_urgency <= 100):
                raise ValueError("Urgency must be between 0 and 100")

            self.priority_queue.update_urgency(tender_id, new_urgency)
            tender['urgency'] = new_urgency
            print(f" Tender {tender_id} urgency updated to {new_urgency}")
        except ValueError as e:
            print(f" Invalid input: {e}")

    def view_pending_queue(self):
        """View all pending tenders sorted by urgency (highest first)."""
        if self.priority_queue.is_empty():
            print(" No pending tenders")
            return

        print(f"\n{'='*80}")
        print(f"{'PENDING TENDERS (sorted by urgency - highest first)':^80}")
        print(f"{'='*80}\n")

        sorted_tenders = self.priority_queue.get_all_sorted()
        for i, tender in enumerate(sorted_tenders, 1):
            self._print_tender_compact(tender, index=i)

        print(f"\nTotal Pending: {len(sorted_tenders)}")

    def view_approved_log_forward(self):
        """View approved tenders in chronological order (oldest -> newest)."""
        if self.audit_log.is_empty():
            print(" No approved tenders")
            return

        print(f"\n{'='*80}")
        print(f"{'APPROVED AUDIT LOG (Chronological: Oldest -> Newest)':^80}")
        print(f"{'='*80}\n")

        tenders = self.audit_log.forward_traverse()
        for i, tender in enumerate(tenders, 1):
            self._print_tender_compact(tender, index=i, show_date='approval_date')

        print(f"\nTotal Approved: {len(tenders)}")

    def view_approved_log_backward(self):
        """View approved tenders in reverse chronological order (newest -> oldest)."""
        if self.audit_log.is_empty():
            print(" No approved tenders")
            return

        print(f"\n{'='*80}")
        print(f"{'APPROVED AUDIT LOG (Reverse: Newest -> Oldest)':^80}")
        print(f"{'='*80}\n")

        tenders = self.audit_log.backward_traverse()
        for i, tender in enumerate(tenders, 1):
            self._print_tender_compact(tender, index=i, show_date='approval_date')

        print(f"\nTotal Approved: {len(tenders)}")

    def search_by_sector(self):
        """Search approved tenders by sector."""
        sector = input("Enter sector name: ").strip()
        results = self.audit_log.search_by_sector(sector)

        if results:
            print(f"\n{'='*80}")
            print(f"{'SEARCH RESULTS':^80} - Sector: {sector}")
            print(f"{'='*80}\n")
            for i, tender in enumerate(results, 1):
                self._print_tender_compact(tender, index=i)
            print(f"\nFound: {len(results)} tenders")
        else:
            print(f" No approved tenders found in sector: {sector}")

    def search_by_budget_range(self):
        """Search approved tenders by budget range."""
        try:
            min_budget = int(input("Enter minimum budget: "))
            max_budget = int(input("Enter maximum budget: "))

            if min_budget > max_budget:
                print(" Minimum budget cannot exceed maximum")
                return

            results = self.audit_log.search_by_budget_range(min_budget, max_budget)

            if results:
                print(f"\n{'='*80}")
                print(f"{'SEARCH RESULTS':^80} - Budget Range: ${min_budget:,} - ${max_budget:,}")
                print(f"{'='*80}\n")
                for i, tender in enumerate(results, 1):
                    self._print_tender_compact(tender, index=i)
                print(f"\nFound: {len(results)} tenders")
            else:
                print(f" No approved tenders in budget range: ${min_budget:,} - ${max_budget:,}")

        except ValueError:
            print(" Invalid budget input")

    def view_statistics(self):
        """Display system statistics."""
        pending_count = self.priority_queue.size()
        approved_count = self.audit_log.size()
        rejected_count = len(self.rejected_tenders)
        total = pending_count + approved_count + rejected_count

        print(f"\n{'='*80}")
        print(f"{'SYSTEM STATISTICS':^80}")
        print(f"{'='*80}\n")

        if total == 0:
            print("No tenders in system")
            return

        total_approved_budget = sum(t['budget'] for t in self.audit_log.forward_traverse())
        avg_urgency_pending = sum(t['urgency'] for t in self.priority_queue.heap) // pending_count if pending_count > 0 else 0

        print(f"Total Tenders Loaded:     {total}")
        print(f"Pending:                  {pending_count} ({100*pending_count/total:.1f}%)")
        print(f"Approved:                 {approved_count} ({100*approved_count/total:.1f}%)")
        print(f"Rejected:                 {rejected_count} ({100*rejected_count/total:.1f}%)")

        print(f"\nProcessed (Approved/Rejected): {self.processed_count}")

        if approved_count > 0:
            print(f"Total Approved Budget:    ${total_approved_budget:,}")
            print(f"Avg Approved Budget:      ${total_approved_budget//approved_count:,}")

        if pending_count > 0:
            print(f"Avg Pending Urgency:      {avg_urgency_pending}")
            next_tender = self.priority_queue.peek()
            if next_tender:
                print(f"Next Priority Tender:     {next_tender['id']} (Urgency: {next_tender['urgency']})")

        all_tenders_list = list(self.all_tenders.values())
        sectors = set(t['sector'] for t in all_tenders_list)

        print(f"\nSectors Represented:      {len(sectors)}")
        for sector in sorted(sectors):
            count = sum(1 for t in all_tenders_list if t['sector'] == sector)
            print(f"  - {sector}: {count}")

    def _print_tender(self, tender, header="TENDER"):
        """Print a single tender with full details."""
        print(f"\n{header} - ID: {tender['id']}")
        print(f"  Budget:        ${tender['budget']:,}")
        print(f"  Urgency:       {tender['urgency']}/100")
        print(f"  Sector:        {tender['sector']}")
        print(f"  Submitted:     {tender['date_submitted']}")
        print(f"  Status:        {tender['status'].upper()}")

        if 'approval_date' in tender:
            print(f"  Approved:      {tender['approval_date']}")

        if 'rejection_date' in tender:
            print(f"  Rejected:      {tender['rejection_date']}")

    def _print_tender_compact(self, tender, index=None, show_date=None):
        """Print tender in compact format."""
        prefix = f"{index}. " if index else ""
        date_str = f" | {tender.get(show_date, '')}" if show_date and show_date in tender else ""

        print(
            f"{prefix}{tender['id']:12} | Budget: ${tender['budget']:>12,} | "
            f"Urgency: {tender['urgency']:>3}/100 | {tender['sector']:15}{date_str}"
        )

    def display_menu(self):
        """Display main menu and handle user input."""
        while True:
            print(f"\n{'='*80}")
            print(f"{'GOVERNMENT TENDER PRIORITIZATION SYSTEM':^80}")
            print(f"{'='*80}")

            print(f"\n1. Load Tenders from CSV")
            print(f"2. View Next Urgent Tender")
            print(f"3. Approve Highest Priority Tender")
            print(f"4. Reject Highest Priority Tender")
            print(f"5. Update Tender Urgency Score")
            print(f"6. View All Pending Tenders (by urgency)")
            print(f"7. View Approved Log (Chronological ->)")
            print(f"8. View Approved Log (Reverse <-)")
            print(f"9. Search Approved by Sector")
            print(f"10. Search Approved by Budget Range")
            print(f"11. View Statistics")
            print(f"12. Exit")

            print(f"\n{'-'*80}")

            choice = input("Select option (1-12): ").strip()

            if choice == '1':
                filename = input("Enter CSV filename (or press Enter for 'tenders.csv'): ").strip()

                if not filename:
                    filename = 'tenders.csv'

                print(f"\n Loading tenders from '{filename}'...")
                count = self.load_tenders_from_csv(filename)
                print(f" Loaded {count} tenders")

            elif choice == '2':
                self.view_next_urgent()

            elif choice == '3':
                self.approve_tender()

            elif choice == '4':
                self.reject_tender()

            elif choice == '5':
                self.update_urgency()

            elif choice == '6':
                self.view_pending_queue()

            elif choice == '7':
                self.view_approved_log_forward()

            elif choice == '8':
                self.view_approved_log_backward()

            elif choice == '9':
                self.search_by_sector()

            elif choice == '10':
                self.search_by_budget_range()

            elif choice == '11':
                self.view_statistics()

            elif choice == '12':
                print("\n Thank you for using the Tender Prioritization System!")
                break

            else:
                print(" Invalid option. Please select 1-12.")


def main():
    """Entry point for the application."""
    system = TenderSystem()
    system.display_menu()


if __name__ == '__main__':
    main()