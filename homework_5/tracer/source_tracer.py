from functools import wraps


def tracer(function):
    """Показать вызовы и возвраты рекурсивной функции с отступами."""
    depth = 0

    @wraps(function)
    def wrapper(*args, **kwargs):
        nonlocal depth

        print(
            f"{'  ' * depth}-> {function.__name__}("
            + ", ".join(
                [repr(value) for value in args]
                + [f"{name}={value!r}" for name, value in kwargs.items()]
            )
            + ")"
        )
        depth += 1
        try:
            result = function(*args, **kwargs)
        finally:
            depth -= 1

        print(f"{'  ' * depth}<- {function.__name__} = {result!r}")
        return result

    return wrapper


@tracer
def fibonacci(n):
    """Вычислить число Фибоначчи для целого n >= 0."""
    if n < 0:
        raise ValueError("n должно быть неотрицательным")
    if n < 2:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


if __name__ == "__main__":
    fibonacci(3)
