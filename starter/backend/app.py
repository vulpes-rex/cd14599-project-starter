from flask import Flask, request, jsonify, send_from_directory
from backend.order_tracker import OrderNotFoundException, OrderTracker, OrderExistsException
from backend.in_memory_storage import InMemoryStorage

app = Flask(__name__, static_folder='../frontend')
in_memory_storage = InMemoryStorage()
order_tracker = OrderTracker(in_memory_storage)

@app.route('/')
def serve_index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/<path:filename>')
def serve_static(filename):
    return send_from_directory(app.static_folder, filename)

@app.route('/api/orders', methods=['POST'])
def add_order_api():
    data = request.get_json()
    try:
        order_id = order_tracker.add_order(data["order_id"], data["item_name"], data["quantity"], data["customer_id"], data.get("status", "pending"))
        order = order_tracker.get_order_by_id(order_id)
        return jsonify(order), 201
    except OrderExistsException:
        return jsonify({"error": "Order already exists"}), 409
    except Exception as e:
        return jsonify({"error": str(e)}), 400

@app.route('/api/orders/<string:order_id>', methods=['GET'])
def get_order_api(order_id):
    try:
        data = order_tracker.get_order_by_id(order_id)
        return jsonify(data), 200
    except OrderNotFoundException:
        return jsonify({"error": "Order not found"}), 404

@app.route('/api/orders/<string:order_id>/status', methods=['PUT'])
def update_order_status_api(order_id):
    data = request.get_json()
    new_status = data.get("new_status")
    if not new_status or not isinstance(new_status, str):
        return jsonify({"error": "Missing or invalid 'status' in request body"}), 400
    try:
        success = order_tracker.update_order_status(order_id, new_status)
        if success:
            order = order_tracker.get_order_by_id(order_id)
            return jsonify(order), 200
    except OrderNotFoundException:
        return jsonify({"error": "Order not found"}), 404
    

@app.route('/api/orders', methods=['GET'])
def list_orders_api():
    status = request.args.get("status")
    if status is None:
        data = order_tracker.list_all_orders()
        return jsonify(data), 200
    try:
        data = order_tracker.list_orders_by_status(status)
        return jsonify(data), 200
    except ValueError as e:
        return jsonify({"error": str(e)}), 400
    

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=5001, debug=True)
