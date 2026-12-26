#!/usr/bin/env python3


class Plant:
    def __init__(
        self, name: str, height: float, age: int, growth_rate: float = 0
    ) -> None:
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
    plants = [
        Plant("Rose", 25, 30),
        Plant("Oak", 200, 365),
        Plant("Sunflower", 80, 45),
        Plant("Cactus", 15, 120),
        Plant("Fern", 15, 120),
    ]
    print("=== Plant Factory Output ===")
    for plant in plants:
        print("Created:", end=" ")
        plant.show()


if __name__ == "__main__":
    main()
