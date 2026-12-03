from flask import Blueprint, jsonify, request

inventory_bp = Blueprint("inventory", __name__)

# In-memory storage for the initial version. Data resets when the app restarts.
inventory = {}
next_id = 1

@inventory_bp.route("/", methods=["GET"])
def home():
    return jsonify({"message": "Inventory Management System API is running"})

@inventory_bp.route("/inventory", methods=["POST"])
def add_item():
    global next_id
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    name = data.get("name")
    quantity = data.get("quantity")
    if not isinstance(name, str) or not name.strip():
        return jsonify({"error": "Item name is required"}), 400
    if type(quantity) is not int or quantity < 0:
        return jsonify({"error": "Quantity must be a non-negative integer"}), 400

    item = {"id": next_id, "name": name.strip(), "quantity": quantity}
    inventory[next_id] = item
    next_id += 1
    return jsonify(item), 201

@inventory_bp.route("/inventory", methods=["GET"])
def get_items():
    return jsonify(list(inventory.values()))

@inventory_bp.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = inventory.get(item_id)
    if item is None:
        return jsonify({"error": "Item not found"}), 404
    return jsonify(item)

@inventory_bp.route("/inventory/<int:item_id>", methods=["PUT"])
def update_item(item_id):
    item = inventory.get(item_id)
    if item is None:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Invalid JSON"}), 400

    quantity = data.get("quantity")
    if type(quantity) is not int or quantity < 0:
        return jsonify({"error": "Invalid quantity"}), 400

    item["quantity"] = quantity
    return jsonify(item)

@inventory_bp.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    if item_id not in inventory:
        return jsonify({"error": "Item not found"}), 404
    del inventory[item_id]
    return jsonify({"message": "Item deleted successfully"})
