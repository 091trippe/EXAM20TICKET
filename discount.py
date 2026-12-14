# Білет № 20, завдання 3
# Клас Discount з методом apply(price), який повертає ціну зі знижкою 5%.


class Discount:
    def apply(self, price):
        return price * 0.95  # знижка 5%


if __name__ == "__main__":
    discount = Discount()
    price = 200
    print(f"Ціна {price} зі знижкою 5%: {discount.apply(price)}")
