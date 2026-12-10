class Guest:
    def __init__(self, name: str, phone: str):
        self.name = name
        self.phone = phone

    def show_info(self):
        print("Інформація про гостя:")
        print(f"Ім'я: {self.name}")
        print(f"Телефон: {self.phone}")


class Room:
    def __init__(self, number: int, room_type: str, price: float):
        self.number = number
        self.room_type = room_type
        self.price = price

    def show_info(self):
        print("Інформація про номер:")
        print(f"Номер: {self.number}")
        print(f"Тип: {self.room_type}")
        print(f"Ціна за ніч: {self.price} грн")


class Booking:
    def __init__(self, guest: Guest, room: Room, nights: int):
        self.guest = guest
        self.room = room
        self.nights = nights

    def calculate_price(self) -> float:
        return self.room.price * self.nights

    def show_booking(self):
        print("=== БРОНЮВАННЯ ГОТЕЛЮ ===")
        print()
        self.guest.show_info()
        print()
        self.room.show_info()
        print()
        print(f"Кількість ночей: {self.nights}")
        print("-" * 26)
        print(f"ЗАГАЛЬНА ВАРТІСТЬ: {self.calculate_price()} грн")
        print("Бронювання успішно створено!")


# Додаткові вимоги
guest = Guest("Олександр Петренко", "0671234567")
room = Room(205, "Люкс", 1500)
booking = Booking(guest, room, 3)

booking.show_booking()
