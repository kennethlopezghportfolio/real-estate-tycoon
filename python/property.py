class Property:
    def __init__(self, price, address, rent, monthly_expenses):
        self.price = price
        self.address = address
        self.rent = rent
        self.monthly_expenses = monthly_expenses

    def calculate_cash_flow(self):
        return self.rent - self.monthly_expenses