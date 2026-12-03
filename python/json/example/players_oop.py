
import json


# =====================================
# КЛАС ГРАВЦЯ
# =====================================

class Player:
    def __init__(self, nickname, points):
        self.nickname = nickname
        self.points = points

    def calculate_average(self):
        if len(self.points) == 0:
            return 0

        return sum(self.points) / len(self.points)

    def get_best_score(self):
        if len(self.points) == 0:
            return 0

        return max(self.points)

    def add_points(self, value):
        self.points.append(value)

    def to_dict(self):
        return {
            "nickname": self.nickname,
            "points": self.points,
            "average_points": self.calculate_average()
        }


# =====================================
# КЛАС УПРАВЛІННЯ ГРАВЦЯМИ
# =====================================

class PlayerManager:
    def __init__(self):
        self.players = []

    # Завантаження з JSON
    def load(self, filename):
        try:
            with open(filename, "r", encoding="utf-8") as file:
                data = json.load(file)

            self.players = []

            for item in data["players"]:
                player = Player(
                    item["nickname"],
                    item["points"]
                )

                self.players.append(player)

            print("Дані завантажено!")

        except FileNotFoundError:
            print("Файл не знайдено. Починаємо без гравців.")

        except (json.JSONDecodeError, KeyError, TypeError):
            print("Помилка у структурі JSON-файлу.")

    # Збереження у JSON
    def save(self, filename):
        data = {
            "players": [
                player.to_dict()
                for player in self.players
            ]
        }

        with open(filename, "w", encoding="utf-8") as file:
            json.dump(data, file, ensure_ascii=False, indent=4)

        print("Дані збережено!")

    # Пошук гравця
    def find_player(self, nickname):
        for player in self.players:
            if player.nickname.lower() == nickname.lower():
                return player

        return None

    # Додавання гравця
    def add_player(self, nickname):
        if not nickname.strip():
            print("Нікнейм не може бути порожнім!")
            return

        if self.find_player(nickname):
            print("Такий гравець вже існує!")
            return

        player = Player(nickname, [])
        self.players.append(player)

        print("Гравця додано!")

    # Додавання очок
    def add_points(self, nickname, value):
        player = self.find_player(nickname)

        if player is None:
            print("Гравця не знайдено!")
            return

        if value < 0:
            print("Кількість очок не може бути від'ємною!")
            return

        player.add_points(value)
        print("Очки додано!")

    # Найкращий гравець
    def get_best_player(self):
        players_with_points = [
            player for player in self.players
            if player.points
        ]

        if not players_with_points:
            return None

        return max(
            players_with_points,
            key=lambda player: player.calculate_average()
        )


# =====================================
# КЛАС КОНСОЛЬНОГО ЗАСТОСУНКУ
# =====================================

class GameApp:
    def __init__(self):
        self.manager = PlayerManager()
        self.filename = "players.json"

    # Показати всіх гравців
    def show_players(self):
        print("\n--- СПИСОК ГРАВЦІВ ---")

        if not self.manager.players:
            print("Гравців поки немає.")
            return

        for player in self.manager.players:
            print(f"\nГравець: {player.nickname}")
            print(f"Очки: {player.points}")
            print(f"Середній результат: {player.calculate_average():.2f}")
            print(f"Найкращий результат: {player.get_best_score()}")

    # Додавання нового гравця
    def add_player(self):
        nickname = input("Введіть нікнейм: ").strip()
        self.manager.add_player(nickname)

    # Додавання результату
    def add_points(self):
        nickname = input("Введіть нікнейм гравця: ").strip()

        try:
            points = int(input("Введіть кількість очок: "))
            self.manager.add_points(nickname, points)

        except ValueError:
            print("Потрібно ввести ціле число!")

    # Показати найкращого гравця
    def show_best_player(self):
        player = self.manager.get_best_player()

        if player is None:
            print("Поки немає результатів.")
            return

        print("\n--- НАЙКРАЩИЙ ГРАВЕЦЬ ---")
        print(f"Нікнейм: {player.nickname}")
        print(f"Середній результат: {player.calculate_average():.2f}")

    # Головне меню
    def run(self):
        self.manager.load(self.filename)

        while True:
            print("\n========== МЕНЮ ==========")
            print("1. Переглянути всіх гравців")
            print("2. Додати нового гравця")
            print("3. Додати очки гравцю")
            print("4. Показати найкращого гравця")
            print("5. Зберегти результати")
            print("0. Вийти")
            print("==========================")

            choice = input("Ваш вибір: ")

            if choice == "1":
                self.show_players()

            elif choice == "2":
                self.add_player()

            elif choice == "3":
                self.add_points()

            elif choice == "4":
                self.show_best_player()

            elif choice == "5":
                self.manager.save(self.filename)

            elif choice == "0":
                self.manager.save(self.filename)
                print("Програму завершено!")
                break

            else:
                print("Невідома команда!")


# =====================================
# ЗАПУСК ПРОГРАМИ
# =====================================

if __name__ == "__main__":
    app = GameApp()
    app.run()
