#!/usr/bin/env python3
class Plant:
    def __init__(self, name: str, height: float, days: int,
                 daily_growth: float = 1.0) -> None:
        self.name = name
        self.height = height
        self.days = days
        self.daily_growth = daily_growth
        self.total_growth_length: float = 0

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.days} days old")

    def grow(self) -> None:
        self.height += self.daily_growth
        self.total_growth_length += self.daily_growth

    def age(self) -> None:
        self.days += 1


def main() -> None:
    plants = [
        Plant("Rose", 25.0, 30),
        Plant("Oak", 200.0, 365),
        Plant("Cactus", 5.0, 90),
        Plant("Sunflower", 80.0, 45),
        Plant("Fern", 15.0, 120),
    ]
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created: ", end="")
        plant.show()


if __name__ == "__main__":
    main()
