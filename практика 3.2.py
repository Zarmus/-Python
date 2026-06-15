class Product:
    def __init__(self, name, storage_life, weight):
        self.name = name
        self.storage_life = storage_life
        self.weight = weight
        self.category = None
        self.order_items = [] #закaз

    def say(self):
        print(f"Название продукта: {self.name}, Срок годности: {self.storage_life}, Вес: {self.weight}")

    def bind_to_category (self, category):  #прикрепляем продукты к категориям
        self.category = category
        category.products.append(self)

class Client:
    def __init__(self, name, age, favorite_category, total_orders):
        self.name = name
        self.age = age
        self.favorite_category = favorite_category
        self.total_orders = total_orders
        self.orders = []

    def say(self):
        print(f"Клиент: {self.name}, Возраст: {self.age}, Любимая категория: {self.favorite_category}, Кол-ство заказов: {self.total_orders}")

    def place_order(self, order): #размещение заказов
        self.orders.append(order)
        order.client = self
        self.total_orders += 1

class Category_of_Product:
    def __init__(self, name, description, popular, products_count, total_sales):
        self.name = name
        self.description = description
        self.popular = popular
        self.products_count = products_count
        self.total_sales = total_sales
        self.products = []

    def say(self):
        print(f"Название категории: {self.name}, Описание: {self.description}, Популярность: {self.popular}, Количество товаров в этой категориии: {self.total_sales}, Продажи: {self.products_count}")


class Order:
    def __init__(self, order_id, order_date, delivery_address):
        self.order_id = order_id
        self.order_date = order_date
        self.delivery_address = delivery_address
        self.client = None
        self.items = []
        self.total_amount = 0 # общая сумма заказов в руб.

    def say(self):
        client_name = self.client.name
        if self.client:
            print(f"Заказ номер: {self.order_id}, Дата заказа: {self.order_date}, Адрес доставки: {self.delivery_address}")
        else:
            print('Не назначен')

    def add_item(self, product, quantity):
        order_item = Order_item(self, product, quantity)
        self.items.append(order_item)
        product.order_items.append(order_item)
        self.calculate_total()

    def calculate_total(self): #расчет общей суммы
        self.total_amount = sum(item.quantity * item.product.weight for item in self.items)
        # item.product.weight - вес одного товара
        # for item in self.items - перебор всех позиций в заказе
class Order_item:
    def __init__(self, order, product, quantity):
        self.order = order
        self.product = product
        self.quantity = quantity

    def say(self):
        print(f"Товар: {self.product.name}, Сколько товара купили: {self.quantity}")

category1 = Category_of_Product('Фрукты','Бананы, Дыня, Киви, Яблоко', 'Высокая', 24, 1389)
category2 = Category_of_Product('Хлебобулочные изделия', 'Свежовыпеченный хлеб и сладкие булочки', "Высокая", 23, 784)
category3 = Category_of_Product('Молочные продукты', 'Сыр, йогурт, молоко, творог, сырки', 'Высокая', 45, 2400)

product1 = Product('Бананы', '14 дней', 200)
product2 = Product('Киви', ' 7 дней', 150)
product3 = Product('Белый хлеб', '5 дней', 350)
product4 = Product('Булки с корицей', '3 дня', 120)
product5 = Product('Молоко', '3 месяцев', 1031)
product6 = Product('Творог', '7 дней', 250)

# присваиваем продукт к категории
product1.bind_to_category(category1)
product2.bind_to_category(category1)
product3.bind_to_category(category2)
product4.bind_to_category(category2)
product5.bind_to_category(category3)
product6.bind_to_category(category3)

client1 = Client('Walter White', 63, 'Хлебобулочные изделия', 7)
client2 = Client('Soul Goodman', 59, 'Фрукты', 15)
client3 = Client('Fedor Kembrich', 22, 'Молочные продукты', 5)

order1 = Order(21,'13-02-2023', '308 Negra Arroyo Lane, Albuquerque, New Mexico, 87104')
order2 = Order(67, '23-03-2023', '9800 Montgomery Blvd NE, Albuquerque, North Carolina')
order3 = Order(1094, '14-11-2023', 'Гражданская улица, 19')

# добавление товара в заказ
order1.add_item(product1, 4)
order1.add_item(product2, 6)
order1.add_item(product4, 4)
order2.add_item(product3, 2)
order2.add_item(product5, 3)
order3.add_item(product6, 3)
order3.add_item(product3, 1)
order3.add_item(product1, 6)

# связь закакзов и клиентов
client1.place_order(order1)
client2.place_order(order2)
client3.place_order(order3)

category1.say()
print('Информация о заказе:')
order1.say()
print()

print('Информация о продуктах:')
product1.say()
print(f"Категория: {product1.category.name}")
print()

print("Информация о клиентах:")
client1.say()
print()

print('Информация о заказах:')
order1.say()
for item in order1.items:
    item.say()




