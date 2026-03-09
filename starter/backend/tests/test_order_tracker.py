import pytest
from unittest.mock import Mock
from ..order_tracker import OrderTracker

# --- Fixtures for Unit Tests ---

@pytest.fixture
def mock_storage():
    """
    Provides a mock storage object for tests.
    This mock will be configured to simulate various storage behaviors.
    """
    mock = Mock()
    # By default, mock get_order to return None (no order found)
    mock.get_order.return_value = None
    # By default, mock get_all_orders to return an empty dict
    mock.get_all_orders.return_value = {}
    return mock

@pytest.fixture
def order_tracker(mock_storage):
    """
    Provides an OrderTracker instance initialized with the mock_storage.
    """
    return OrderTracker(mock_storage)

#
# --- TODO: add test functions below this line ---
#
def test_add_order(order_tracker, mock_storage):
    order_data = {
        "order_id": "1",
        "item_name": "Widget",
        "quantity": 10,
        "customer_id": "cust123",
        "status": "pending"
    }
    order_id = order_tracker.add_order(**order_data)
    mock_storage.save_order.assert_called_once_with(order_data["order_id"], order_data)
    assert order_id == "1"

def test_add_order_raises_error_if_exists(order_tracker, mock_storage):
    order_data = {
        "order_id": "1",
        "item_name": "Widget",
        "quantity": 10,
        "customer_id": "cust123",
        "status": "pending"
    }
    order_tracker.add_order(**order_data)
    mock_storage.get_order.return_value = order_data
    with pytest.raises(Exception):
        order_tracker.add_order(**order_data)

def test_get_order_by_id(order_tracker, mock_storage):
    order_data = {
        "order_id": "1",
        "item_name": "Widget",
        "quantity": 10,
        "customer_id": "cust123",
        "status": "pending"
    }
    mock_storage.get_order.return_value = order_data
    order = order_tracker.get_order_by_id("1")
    mock_storage.get_order.assert_called_once_with("1")
    assert order == order_data

def test_update_order_status(order_tracker, mock_storage):
    order_data = {
        "order_id": "1",
        "item_name": "Widget",
        "quantity": 10,
        "customer_id": "cust123",
        "status": "pending"
    }
    mock_storage.get_order.return_value = order_data
    result = order_tracker.update_order_status("1", "shipped")
    mock_storage.get_order.assert_called_once_with("1")
    assert result is True
    assert order_data["status"] == "shipped"
    mock_storage.save_order.assert_called_once_with(order_data["order_id"], order_data)

def test_list_all_orders(order_tracker, mock_storage):
    orders = {
        "1": {"order_id": "1", "item_name": "Widget", "quantity": 10, "customer_id": "cust123", "status": "pending"},
        "2": {"order_id": "2", "item_name": "Gadget", "quantity": 5, "customer_id": "cust456", "status": "shipped"}
    }
    mock_storage.get_all_orders.return_value = orders
    result = order_tracker.list_all_orders()
    mock_storage.get_all_orders.assert_called_once()
    assert result == list(orders.values())

def test_list_orders_by_status(order_tracker, mock_storage):
    orders = {
        "1": {"order_id": "1", "item_name": "Widget", "quantity": 10, "customer_id": "cust123", "status": "pending"},
        "2": {"order_id": "2", "item_name": "Gadget", "quantity": 5, "customer_id": "cust456", "status": "shipped"}
    }
    mock_storage.get_all_orders.return_value = orders
    result = order_tracker.list_orders_by_status("pending")
    mock_storage.get_all_orders.assert_called_once()
    assert result == [orders["1"]]