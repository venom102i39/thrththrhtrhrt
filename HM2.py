class Product:
    def __init__(self, name, cost, available, date):
        self.name = name
        self.cost = cost
        self.available = available
        self.date = date

class Cart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        if product.available:
            self.products.append(product)
            print(f"{product.name} додано до кошика")
        else:
            print(f"{product.name} зараз немає в наявності")

    def show_products(self):
        if not self.products:
            print("У кошику поки немає продуктів")
        else:
            print("У кошику є такі продукти:")
            for product in self.products:
                print(f"- {product.name} — {product.cost} грн")

    def remove_product(self, name):
        for product in self.products:
            if product.name == name:
                self.products.remove(product)
                print(f"{name} видалено з кошика")
                return
        print(f"Продукт '{name}' не знайдено в кошику")

    def total_cost(self):
        total = sum(product.cost for product in self.products)
        print(f"Загальна вартість покупок: {total} грн")

product1 = Product("Ноутбук", 25000, True, "10.11.2025")
product2 = Product("Мишка", 800, True, "09.11.2025")
product3 = Product("Навушники", 1500, False, "08.11.2025")

cart = Cart()

cart.add_product(product1)
cart.add_product(product2)
cart.add_product(product3)


cart.show_products()

cart.remove_product("Мишка")


cart.show_products()

cart.total_cost()
