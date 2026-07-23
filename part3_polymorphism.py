class Invoice:
    def __init__(self, amount):
        self.amount = amount

    def total(self):
        return self.amount

class Coupon:
    def __init__(self, discount):
        self.discount = discount

    def total(self):
        return -self.discount

class Tax:
    def __init__(self, amount):
        self.amount = amount

    def total(self):
        return self.amount

def sum_totals(items):
    """Uses duck typing to sum up .total() across a mixed list of objects."""
    return sum(item.total() for item in items)


class Cart:
    def __init__(self):
        self.items = []
        
    def add_item(self, item):
        self.items.append(item)

    def __len__(self):
        """Returns the number of items in the internal list."""
        return len(self.items)


if __name__ == "__main__":
    # 1. & 2. Testing Duck Typing
    invoice = Invoice(100.0)
    coupon = Coupon(15.0)
    tax = Tax(8.5)
    
    # A mixed list of completely unrelated classes (no shared parent)
    mixed_items = [invoice, coupon, tax]
    
    print(f"Sum of all totals: {sum_totals(mixed_items)}")  # Should be 100 - 15 + 8.5 = 93.5
    
    # 3. Testing __len__ on Cart
    my_cart = Cart()
    my_cart.add_item("Apple")
    my_cart.add_item("Banana")
    
    print(f"Number of items in the cart: {len(my_cart)}")
