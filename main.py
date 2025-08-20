from cart import Cart
import random

def main():
    pm = ProductManager()
    pm.add_product(Product("Laptop", 3500.00, 5))
    pm.add_product(Product("Mouse", 150.50, 10))
    pm.add_product(Product("Tastatura", 300.00, 7))
    pm.add_product(Product("Boxe",500.00, 8))

    pm.show_products()
    print(f"Valoarea totală a inventarului: {pm.total_value()} RON")

    cart = Cart()
    # Adăugare 3 produse aleator din lista de produse disponibile
    products_sample = random.sample(pm.products, 3)
    for product in products_sample:
        cart.add_product(product)

    cart.show_cart_items()
    print(f"Valoarea totală de plată a coșului: {cart.total_price()} RON")

if __name__ == "__main__":
    main()