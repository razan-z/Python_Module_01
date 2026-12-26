#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int, growth_rate: float) -> None:
        self.name = name
        self.height = height
        self._age = age
        self.growth_rate = growth_rate

    def grow(self) -> None:
        self.height = round((self.height + self.growth_rate), 1)

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self._age} days old")


def main() -> None:
    rose = Plant("Rose", 25, 30, 0.8)
    original_height = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for day in range(1, 8):
        print(f"=== Day {day} ===")
        rose.grow()
        rose.age()
        rose.show()
    print(f"Growth this week: {round((rose.height - original_height), 1)}cm")


if __name__ == "__main__":
    main()
