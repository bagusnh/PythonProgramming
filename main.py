from order import Order
from order_processor import OrderProcessor

order1 = Order("ORD001", "Bagus Nugroho", "2025-10-20", 250000)
order2 = Order("ORD002", "Siti Aminah", "2025-10-21", 175000)
order3 = Order("ORD003", "Andi Wijaya", "2025-10-22", 325000)

processor = OrderProcessor()
processor.add_order(order1)
processor.add_order(order2)
processor.add_order(order3)

processor.display_orders()