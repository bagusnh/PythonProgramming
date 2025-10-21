class Order:
    def __init__(self, order_id, customer_name, order_date, total_amount):
        self.order_id = order_id
        self.customer_name = customer_name
        self.order_date = order_date
        self.total_amount = total_amount

    def calculate_tax(self, tax_rate):
        return self.total_amount * float(tax_rate)
    
    def display_order(self):
        tax = self.calculate_tax(0.11)
        print(f"Order ID: {self.order_id}\n"
            f"Customer Nama: {self.customer_name}\n"
            f"Order Date: {self.order_date}\n"
            f"Total Amount: Rp{self.total_amount:,.0f}\n"
            f"Total Tax: Rp{tax:,.0f}")
        print("-" * 50)
