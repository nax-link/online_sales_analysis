from product import Product
from product_manager import ProductManager

def main():
    pm = ProductManager()
    # Adăugare produse arbitrare
    pm.add_product(Product("Laptop", 3500.00, 5))
    pm.add_product(Product("Mouse", 150.50, 10))
    pm.add_product(Product("Tastatura", 300.00, 7))

    pm.show_products()
    print(f"Valoarea totală a inventarului: {pm.total_value()} RON")

if __name__ == "__main__":
    main()