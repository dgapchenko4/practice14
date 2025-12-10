class Phone:
    def __init__(self, brand: str, model: str, price: int, color: str, storage_gb: str, is_in_stock: bool):
        self.brand = brand
        self.model = model
        self.price = price
        self.current_price = price
        self.color = color
        self.storage_gb = storage_gb
        self.is_in_stock = is_in_stock

    def get_full_name(self) -> str:
        return f'{self.brand} {self.model}'

    def apply_discount(self, discount_percent: float) -> None:
        discount_amount = (self.price * discount_percent) / 100
        self.current_price = self.price - discount_amount

    def check_availability(self) -> str:
        if self.is_in_stock:
            return "В наличии"
        else:
            return "Нет в наличии"

    def __str__(self) -> str:
        return (f"Телефон: {self.get_full_name()}\n"
                f"Цена: {self.current_price} руб.\n"
                f"Цвет: {self.color}\n"
                f"Объём памяти: {self.storage_gb} ГБ\n"
                f"Наличие: {self.check_availability()}")


# Создаём экземпляры класса Phone
phone1 = Phone("Apple", "iPhone 14", 100000, "Чёрный", "128", True)
phone2 = Phone("Samsung", "Galaxy S23", 95000, "Фиолетовый", "256", False)
phone3 = Phone("Xiaomi", "Redmi Note 12", 35000, "Синий", "64", True)
phone4 = Phone("Huawei", "P60 Pro", 80000, "Зелёный", "512", True)

print(phone1)
phone1.apply_discount(10)  # Применяем скидку 10%
print(f"Цена после скидки: {phone1.current_price} руб.")
print('')

print(phone2)
phone2.apply_discount(5)  # Применяем скидку 5%
print(f"Цена после скидки: {phone2.current_price} руб.")
print('')

print(phone3)
phone3.apply_discount(15)  # Применяем скидку 15%
print(f"Цена после скидки: {phone3.current_price} руб.")
print('')

print(phone4)
phone4.apply_discount(7.5)  # Применяем скидку 7.5%
print(f"Цена после скидки: {phone4.current_price} руб.")      
    