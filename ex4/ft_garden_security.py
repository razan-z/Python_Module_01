#!/usr/bin/env python3


class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self._name = name
        self._height = 0.0
        self._age = 0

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

    def show(self) -> None:
        print(f"{self._name}: {self.get_height()}cm, {self.get_age()} days old")


def test_update(plant: Plant, to_change: str, value: int | float) -> None:
    if to_change == "age":
        print(
            f"Age updated: {plant.get_age()} days"
            if plant.set_age(value)
            else "Age update rejected"
        )
    elif to_change == "height":
        print(
            f"Height updated: {plant.get_height()}cm"
            if plant.set_height(value)
            else "Height update rejected"
        )


def main() -> None:
    rose = Plant("Rose", 15, 10)

    print("=== Garden Security System ===")

    print("Plant created:", end=" ")
    rose.show()

    print()
    test_update(rose, "age", 25)
    test_update(rose, "height", 30)

    print()
    test_update(rose, "age", -10)
    test_update(rose, "height", -20)

    print()
    print("Current state:", end=" ")
    rose.show()


if __name__ == "__main__":
    main()
