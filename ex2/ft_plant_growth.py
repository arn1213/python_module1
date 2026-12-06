#!/usr/bin/env python3
class Plant:
    name: str
    height: float
    days: int
    daily_growth: float
    total_growth_length: float = 0

    def show(self) -> None:
        print(f"{self.name}: {round(self.height, 1)}cm, {self.days} days old")

    def grow(self) -> None:
        self.height += self.daily_growth
        self.total_growth_length += self.daily_growth

    def age(self) -> None:
        self.days += 1


def main() -> None:
    rose = Plant()
    rose.name = "Rose"
    rose.height = 25.0
    rose.days = 30
    rose.daily_growth = 0.8
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {round(rose.total_growth_length, 1)}cm")


if __name__ == "__main__":
    main()
