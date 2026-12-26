#!/usr/bin/env python3


class Plant:
    def __init__(
        self, name: str, height: float, age: int, growth_rate: float = 0
    ) -> None:
        self._name = name
        self._height = 0.0
        self._age = 0
        self.growth_rate = growth_rate

        self.set_height(height)
        self.set_age(age)

    def set_height(self, height: float) -> bool:
        if height >= 0:
            self._height = height
            return True
        else:
            print(f"{self._name}: Error, height can't be negative")
            return False

    def set_age(self, age: int) -> bool:
        if age >= 0:
            self._age = age
            return True
        else:
            print(f"{self._name}: Error, age can't be negative")
            return False

    def get_height(self) -> float:
        return self._height

    def get_age(self) -> int:
        return self._age

    def grow(self) -> None:
        self.set_height(round((self.get_height() + self.growth_rate), 1))

    def age(self) -> None:
        self._age += 1

    def show(self) -> None:
        print(f"{self._name}: {self.get_height()}cm, {self.get_age()} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self._bloomed = False

    def bloom(self) -> bool:
        self._bloomed = True

    def show(self) -> None:
        super().show()
        print("Color:", self.color)
        print(
            f"{self._name} is blooming beautifully"
            if self._bloomed
            else f"{self._name} has not bloomed yet"
        )


class Tree(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        print(
            f"Tree {self._name} now produces a shade of {self.get_height()}cm"
            f"long and {self.trunk_diameter}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Vegetable(Plant):
    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        harvest_season: str,
        growth_rate: float,
    ) -> None:
        super().__init__(name, height, age, growth_rate)
        self.harvest_season = harvest_season
        self._nutritional_value = 0

    def show(self) -> None:
        super().show()
        print("Harvest season:", self.harvest_season)
        print("Nutritional value:", self._nutritional_value)

    def grow(self) -> int:
        super().grow()

    def age(self, days: int = 1) -> None:
        for _ in range(days):
            super().age()
        self._nutritional_value += days


def main() -> None:

    print("=== Garden Plant Types ===")

    rose = Flower("Rose", 15, 10, "red")
    print("=== Flower")
    rose.show()
    print("[asking the rose to bloom]")
    rose.bloom()
    rose.show()

    print()
    oak = Tree("Oak", 200, 365, 5)
    print("=== Tree")
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print()
    tomato = Vegetable("Tomato", 5, 10, "April", 43)
    print("=== Vegetable")
    tomato.show()
    print("[make tomato grow and age for 20 days]")
    tomato.grow()
    tomato.age(20)
    tomato.show()


if __name__ == "__main__":
    main()
