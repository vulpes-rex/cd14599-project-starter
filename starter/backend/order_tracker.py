# This module contains the OrderTracker class, which encapsulates the core
# business logic for managing orders.

class OrderTracker:
    """
    Manages customer orders, providing functionalities to add, update,
    and retrieve order information.
    """
    def __init__(self, storage):
        required_methods = ['save_order', 'get_order', 'get_all_orders']
        for method in required_methods:
            if not hasattr(storage, method) or not callable(getattr(storage, method)):
                raise TypeError(f"Storage object must implement a callable '{method}' method.")
        self.storage = storage

    def add_order(self, order_id: str, item_name: str, quantity: int, customer_id: str, status: str = "pending"):
        if self.storage.get_order(order_id):
            raise OrderExistsException(f"Order with ID {order_id} already exists.")
        if item_name is None or not isinstance(item_name, str) or item_name.strip() == "":
            raise ValueError("Invalid or empty 'item_name' parameter")
        if quantity is None or not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Invalid 'quantity' parameter")
        if customer_id is None or not isinstance(customer_id, str) or customer_id.strip() == "":
            raise ValueError("Invalid or empty 'customer_id' parameter")
        if status is None or not isinstance(status, str) or status.strip() == "":
            raise ValueError("Invalid or empty 'status' parameter")
        self.storage.save_order(order_id, {
            "order_id": order_id,
            "item_name": item_name,
            "quantity": quantity,
            "customer_id": customer_id,
            "status": status
        })
        return order_id

    def get_order_by_id(self, order_id: str):
        order = self.storage.get_order(order_id)
        if order is None:
            raise OrderNotFoundException(f"Order with ID {order_id} not found.")
        return order

    def update_order_status(self, order_id: str, new_status: str):
        order = self.storage.get_order(order_id)
        if order is None:
            raise OrderNotFoundException(f"Order with ID {order_id} not found.")
        if order:
            order["status"] = new_status
            self.storage.save_order(order_id, order)
            return True
        return False

    def list_all_orders(self):
        return list(self.storage.get_all_orders().values())

    def list_orders_by_status(self, status: str):
        if not isinstance(status, str) or not status:
            raise ValueError("Invalid or empty 'status' parameter")
        all_orders = self.storage.get_all_orders().values()
        return [order for order in all_orders if order.get("status") == status]

class OrderException(Exception):
    """Base exception class for order-related errors."""
    pass

class OrderExistsException(OrderException):
    """Exception raised when attempting to add an order that already exists."""
    pass

class OrderNotFoundException(OrderException):
    """Exception raised when an order is not found."""
    pass