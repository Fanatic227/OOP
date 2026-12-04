import math


class MathUtils:
    """Collection of static mathematical utility methods."""

    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Return the greatest common divisor of two integers."""
        if isinstance(a, bool) or isinstance(b, bool) or not isinstance(a, int) or not isinstance(b, int):
            raise ValueError("Arguments for gcd must be integers.")
        return math.gcd(a, b)

    @staticmethod
    def is_prime(n: int) -> bool:
        """Return True if integer n is a prime number, False otherwise."""
        if isinstance(n, bool) or not isinstance(n, int):
            raise ValueError("Argument for is_prime must be an integer.")
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False

        limit = math.isqrt(n)
        for divisor in range(3, limit + 1, 2):
            if n % divisor == 0:
                return False
        return True

    @staticmethod
    def factorial(n: int) -> int:
        """Return the factorial of a non-negative integer n."""
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("Factorial argument must be a non-negative integer.")
        return math.factorial(n)

    @staticmethod
    def fibonacci(n: int) -> int:
        """Return the n-th Fibonacci number (F(0)=0, F(1)=1) for non-negative n."""
        if isinstance(n, bool) or not isinstance(n, int) or n < 0:
            raise ValueError("Fibonacci index must be a non-negative integer.")
        a, b = 0, 1
        for _ in range(n):
            a, b = b, a + b
        return a


def demo() -> None:
    """Demonstrate MathUtils static methods without instantiating the class."""
    print(f"gcd(48, 18) = {MathUtils.gcd(48, 18)}")
    print(f"is_prime(17) = {MathUtils.is_prime(17)}, is_prime(1) = {MathUtils.is_prime(1)}")
    print(f"factorial(5) = {MathUtils.factorial(5)}")
    print(f"fibonacci(7) = {MathUtils.fibonacci(7)}")


if __name__ == "__main__":
    demo()