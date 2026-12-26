#!/usr/bin/env python3


class Plant:
    class Stats:
        def __init__(self) -> None:
            self._nb_of_grow = 0
            self._nb_of_age = 0
            self._nb_of_show = 0

        def display(self) -> None:
            print(
                "Stats: "
                f"{self._nb_of_grow} grow, "
                f"{self._nb_of_age} age, "
                f"{self._nb_of_show} show"
            )

    def __init__(
        self, name: str, height: float, age: int, growth_rate: float = 0
    ) -> None:
        self._name = name
        self._height = 0.0
        self._age = 0
        self.growth_rate = growth_rate
        self._stats = self.Stats()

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
        self._stats._nb_of_grow += 1

    def age(self, days: int = 1) -> None:
        self._age += days
        self._stats._nb_of_age += 1

    def show(self) -> None:
        self._stats._nb_of_show += 1
        print(f"{self._name}: {self.get_height()}cm, {self.get_age()} days old")

    @staticmethod
    def check_age(age: int) -> None:
        print(f"Is {age} days more than a year? -> {age > 365}")

    # Now Python treats "Plant" as a string rather than trying to resolve the class immediately.
    # It can finish defining the class without needing Plant to exist at that exact moment.
    # Later, when type annotations are inspected by a type checker or tools, the string can be resolved to the actual class.
    @classmethod
    def create_anonymous(cls) -> "Plant":  # forward reference.
        return cls("Unknown plant", 0.0, 0)


class Flower(Plant):
    def __init__(
        self, name: str, height: float, age: int, color: str, growth_rate: int
    ) -> None:
        super().__init__(name, height, age, growth_rate)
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
    class Stats(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self._nb_of_shade = 0

        def display(self) -> None:
            super().display()
            print(f"{self._nb_of_shade} shade")

    def __init__(
        self,
        name: str,
        height: float,
        age: int,
        trunk_diameter: float,
    ) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self._stats = self.Stats()

    def produce_shade(self) -> None:
        self._stats._nb_of_shade += 1
        print(
            f"Tree {self._name} now produces a shade of {self.get_height()}cm "
            f"long and {self.trunk_diameter}cm wide."
        )

    def show(self) -> None:
        super().show()
        print(f"Trunk diameter: {self.trunk_diameter}cm")


class Seed(Flower):
    def __init__(
        self, name: str, height: float, age: int, color: str, growth_rate: float
    ) -> None:
        super().__init__(name, height, age, color, growth_rate)
        self._seeds = 0

    def bloom(self) -> None:
        super().bloom()
        self._seeds = 42

    def show(self) -> None:
        super().show()
        print(f"Seed: {self._seeds}")


def display_statistics(plant: Plant) -> None:
    print(f"[statistics for {plant._name}]")
    plant._stats.display()


def main() -> None:

    print("=== Garden statistics ===")

    print("=== Check year-old")
    Plant.check_age(30)
    Plant.check_age(400)

    print()
    print("=== Flower")
    rose = Flower("Rose", 15, 10, "red", 8)
    rose.show()
    display_statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow()
    rose.bloom()
    rose.show()
    display_statistics(rose)

    print()
    print("=== Tree")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    display_statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    display_statistics(oak)

    print()
    print("=== Seed")
    sunflower = Seed("Sunflower", 80, 45, "yellow", 30)
    sunflower.show()
    print("[make sunflower grow, age and bloom]")
    sunflower.grow()
    sunflower.age(20)
    sunflower.bloom()
    sunflower.show()
    display_statistics(sunflower)

    print()
    print("=== Anonymous")
    anonymous = Plant.create_anonymous()
    anonymous.show()
    display_statistics(anonymous)


if __name__ == "__main__":
    main()
