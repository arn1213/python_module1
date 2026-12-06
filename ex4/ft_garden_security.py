#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float, days: int,
                 daily_growth: float = 1.0) -> None:
        self.name = name
        self._height: float = 0
        self.set_height(height)
        self._days = 0
        self.set_age(days)
        self.daily_growth = daily_growth
        self.total_growth_length: float = 0

    def show(self) -> None:
        print(f"{self.name}: {self._height:.1f}cm, {self._days} days old")

    def grow(self) -> None:
        self._height += self.daily_growth
        self.total_growth_length += self.daily_growth

    def age(self) -> None:
        self._days += 1

    def set_height(self, height: float) -> None:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return
        self._height = height

    def set_age(self, days: int) -> None:
        if days < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return
        self._days = days

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._days


def main() -> None:
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15.0, 10)
    print("Plant created: ", end="")
    rose.show()
    print()
    rose.set_height(25)
    rose.set_age(30)
    print(f"Height updated: {rose.get_height()}cm")
    print(f"Age updated: {rose.get_age()} days")
    print()
    rose.set_height(-25)
    rose.set_age(-30)
    print()
    print("Current state: ", end="")
    rose.show()


if __name__ == "__main__":
    main()
