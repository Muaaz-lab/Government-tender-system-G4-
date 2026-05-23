from flask import Flask, request, jsonify, render_template
from tender_system import TenderSystem
from max_heap import MaxHeap
from doubly_linked_list import DoublyLinkedList
import os

app = Flask(__name__)
system = TenderSystem()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/load', methods=['POST'])
def load_tenders():
    data = request.json or {}
    filename = data.get('filename', 'tenders.csv')
    
    # Reset system state for a fresh load if desired, but we'll just append as original logic does
    count = system.load_tenders_from_csv(filename)
    if count > 0:
        return jsonify({'status': 'success', 'message': f'Loaded {count} tenders.', 'count': count})
    else:
        return jsonify({'status': 'error', 'message': f'Failed to load from {filename} or 0 tenders found.'}), 400

@app.route('/api/next', methods=['GET'])
def get_next():
    tender = system.priority_queue.peek()
    if tender:
        return jsonify({'status': 'success', 'tender': tender})
    return jsonify({'status': 'error', 'message': 'No tenders in queue'})

@app.route('/api/approve', methods=['POST'])
def approve_tender():
    tender = system.priority_queue.peek()
    if tender:
        system.approve_tender()
        return jsonify({'status': 'success', 'message': f'Tender {tender["id"]} approved.', 'tender': tender})
    return jsonify({'status': 'error', 'message': 'No tenders to approve'}), 400

@app.route('/api/reject', methods=['POST'])
def reject_tender():
    tender = system.priority_queue.peek()
    if tender:
        system.reject_tender()
        return jsonify({'status': 'success', 'message': f'Tender {tender["id"]} rejected.', 'tender': tender})
    return jsonify({'status': 'error', 'message': 'No tenders to reject'}), 400

@app.route('/api/update_urgency', methods=['POST'])
def update_urgency():
    data = request.json or {}
    tender_id = data.get('tender_id', '').strip()
    new_urgency = data.get('urgency')
    
    if tender_id not in system.all_tenders:
        return jsonify({'status': 'error', 'message': f'Tender {tender_id} not found'}), 404
        
    tender = system.all_tenders[tender_id]
    if tender['status'] != 'pending':
        return jsonify({'status': 'error', 'message': f'Cannot update {tender["status"]} tender'}), 400
        
    try:
        new_urgency = int(new_urgency)
        if not (0 <= new_urgency <= 100):
            raise ValueError()
        
        system.priority_queue.update_urgency(tender_id, new_urgency)
        tender['urgency'] = new_urgency
        return jsonify({'status': 'success', 'message': f'Urgency updated to {new_urgency}'})
    except ValueError:
        return jsonify({'status': 'error', 'message': 'Invalid urgency value. Must be 0-100.'}), 400

@app.route('/api/pending', methods=['GET'])
def get_pending():
    if system.priority_queue.is_empty():
        return jsonify({'status': 'success', 'tenders': []})
    
    sorted_tenders = system.priority_queue.get_all_sorted()
    return jsonify({'status': 'success', 'tenders': sorted_tenders})

@app.route('/api/approved_forward', methods=['GET'])
def get_approved_forward():
    if system.audit_log.is_empty():
        return jsonify({'status': 'success', 'tenders': []})
    return jsonify({'status': 'success', 'tenders': system.audit_log.forward_traverse()})

@app.route('/api/approved_backward', methods=['GET'])
def get_approved_backward():
    if system.audit_log.is_empty():
        return jsonify({'status': 'success', 'tenders': []})
    return jsonify({'status': 'success', 'tenders': system.audit_log.backward_traverse()})

@app.route('/api/search/sector', methods=['GET'])
def search_sector():
    sector = request.args.get('sector', '').strip()
    if not sector:
        return jsonify({'status': 'error', 'message': 'Sector required'}), 400
        
    results = system.audit_log.search_by_sector(sector)
    return jsonify({'status': 'success', 'tenders': results})

@app.route('/api/search/budget', methods=['GET'])
def search_budget():
    try:
        min_budget = int(request.args.get('min', 0))
        max_budget = int(request.args.get('max', 0))
        if min_budget > max_budget:
            return jsonify({'status': 'error', 'message': 'Min budget cannot exceed max budget'}), 400
            
        results = system.audit_log.search_by_budget_range(min_budget, max_budget)
        return jsonify({'status': 'success', 'tenders': results})
    except ValueError:
        return jsonify({'status': 'error', 'message': 'Invalid budget values'}), 400

@app.route('/api/stats', methods=['GET'])
def get_stats():
    pending_count = system.priority_queue.size()
    approved_count = system.audit_log.size()
    rejected_count = len(system.rejected_tenders)
    total = pending_count + approved_count + rejected_count
    
    stats = {
        'total': total,
        'pending': pending_count,
        'approved': approved_count,
        'rejected': rejected_count,
        'processed': system.processed_count
    }
    
    if approved_count > 0:
        total_approved_budget = sum(t['budget'] for t in system.audit_log.forward_traverse())
        stats['total_approved_budget'] = total_approved_budget
        stats['avg_approved_budget'] = total_approved_budget // approved_count
    else:
        stats['total_approved_budget'] = 0
        stats['avg_approved_budget'] = 0
        
    if pending_count > 0:
        avg_urgency_pending = sum(t['urgency'] for t in system.priority_queue.heap) // pending_count
        stats['avg_urgency_pending'] = avg_urgency_pending
    else:
        stats['avg_urgency_pending'] = 0
        
    all_tenders_list = list(system.all_tenders.values())
    sectors = set(t['sector'] for t in all_tenders_list)
    stats['sectors_count'] = len(sectors)
    
    sector_breakdown = {}
    for sector in sorted(sectors):
        sector_breakdown[sector] = sum(1 for t in all_tenders_list if t['sector'] == sector)
        
    stats['sector_breakdown'] = sector_breakdown
    
    return jsonify({'status': 'success', 'stats': stats})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
