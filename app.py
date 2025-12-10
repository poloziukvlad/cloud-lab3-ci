def add(a: int, b: int) -> int:
    """Повертає суму двох цілих чисел a і b."""
    return a + b


if __name__ == "__main__":
    # Проста демонстрація роботи функції
    x = 2
    y = 3
    print(f"{x} + {y} = {add(x, y)}")
