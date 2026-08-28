class Property:
    def __init__(self, price, address, rent, monthly_expenses):
        self.price = price
        self.address = address
        self.rent = rent
        self.monthly_expenses = monthly_expenses

    def calculate_cash_flow(self):
        return self.rent - self.monthly_expenses

    def calculate_roi(self):
        annual_cash_flow = self.calculate_cash_flow() * 12
        roi = (annual_cash_flow / self.price) * 100
        return roi

    def calculate_cap_rate(self):
        cap_rate = (self.calculate_cash_flow() * 12) / self.price * 100
        return cap_rate
    