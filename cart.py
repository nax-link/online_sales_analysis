import random
from product import Product

class Cart:
    def __init__(self):
        self.cart_items = []

    def add_product(self, product: Product):
        # Se adaugă o copie sau referință dacă intenționat
        self.cart_items.append(product)

    def total_price(self):
        return sum(p.price * p.quantity for p in self.cart_items)

    def show_cart_items(self):
        if not self.cart_items:
            print("Coșul este gol.")
            return
        print("Produsele din coș:")
        for product in self.cart_items:
            product.display_info()