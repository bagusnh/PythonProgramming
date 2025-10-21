from order import Order

class OrderProcessor:
    def __init__(self):
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)
    
    def calculate_total_revenue(self):
        total_revenue = 0
        for order in self.orders:
            total_revenue += order.total_amount
        return total_revenue
    
    def calculate_total_tax(self, tax_rate):
        total_tax = 0
        for order in self.orders:
            total_tax += order.calculate_tax(tax_rate)
        return total_tax
    
    def display_orders(self):
        print("Daftar Pesanan:")
        print("-" * 50)

        for order in self.orders:
            order.display_order()

        total_revenue = self.calculate_total_revenue()
        total_tax = self.calculate_total_tax(0.11)
        print(f"Total Revenue: Rp {total_revenue:,.0f}")
        print(f"Total Tax: Rp {total_tax:,.0f}")
